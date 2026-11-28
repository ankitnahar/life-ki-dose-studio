#!/usr/bin/env python3
"""Submit the included SDXL API prompt to local ComfyUI. Prints queue ID, not completion."""
import json,urllib.request
from pathlib import Path
root=Path(__file__).resolve().parents[1]
prompt=json.loads((root/'workflows/sdxl-reference-api.json').read_text())
request=urllib.request.Request('http://127.0.0.1:8188/prompt',data=json.dumps({'prompt':prompt}).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(request,timeout=30) as response: print(response.read().decode())
