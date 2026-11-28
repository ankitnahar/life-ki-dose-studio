#!/usr/bin/env python3
"""Opt-in, pinned downloads with size and SHA-256 verification. No API fees."""
import argparse, hashlib, json, shutil, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda:f.read(8*1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('group',choices=['image','video','all'])
    p.add_argument('--download',action='store_true',help='Actually download; default only prints plan')
    args=p.parse_args()
    rows=[m for m in json.loads((ROOT/'config/models.json').read_text()) if args.group=='all' or m['group']==args.group]
    base=ROOT/'runtime/ComfyUI/models'
    total=sum(m['bytes'] for m in rows)
    for m in rows: print(f"{m['directory']}/{Path(m['path']).name}: {m['bytes']/1e9:.2f} GB")
    print(f'Total selected: {total/1e9:.2f} GB (decimal). Existing verified files are skipped.')
    if not args.download:
        print('Plan only. Read docs/models.md, then add --download.'); return
    if not (ROOT/'runtime/ComfyUI/main.py').is_file(): p.error('Run setup.sh first')
    base.mkdir(parents=True,exist_ok=True)
    for m in rows:
        out=base/m['directory']/Path(m['path']).name
        out.parent.mkdir(parents=True,exist_ok=True)
        if out.exists():
            if out.stat().st_size==m['bytes'] and digest(out)==m['sha256']:
                print('Verified; skipping',out.name); continue
            raise SystemExit(f'Existing file failed verification: {out}. Move it aside before retrying.')
        part=out.with_suffix(out.suffix+'.part')
        # Failed partial downloads are restarted, never treated as complete models.
        if part.exists(): part.unlink()
        if shutil.disk_usage(base).free < m['bytes']+5_000_000_000:
            raise SystemExit('Insufficient disk: need this model plus 5 GB free margin')
        url=f"https://huggingface.co/{m['repo']}/resolve/{m['revision']}/{m['path']}"
        print('Downloading',out.name,flush=True)
        with urllib.request.urlopen(url,timeout=120) as response,part.open('wb') as f:
            shutil.copyfileobj(response,f,length=8*1024*1024)
        if part.stat().st_size!=m['bytes'] or digest(part)!=m['sha256']:
            part.unlink(); raise SystemExit('Download failed size/hash check')
        part.replace(out)
        print('Verified',out.name,flush=True)
if __name__=='__main__': main()
