#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
command -v git >/dev/null
command -v python3 >/dev/null
python3 -c 'import sys; assert sys.version_info >= (3, 10), "Python 3.10+ required"'
# Use an NVIDIA PyTorch image; inherit its working CUDA build instead of guessing one.
python3 -c 'import torch; assert torch.cuda.is_available(), "Choose an NVIDIA PyTorch/CUDA instance first"; x=torch.ones(1,device="cuda"); print(torch.cuda.get_device_name(), x.item())'
mkdir -p "$ROOT/runtime"
TARGET="$ROOT/runtime/ComfyUI"
REF="$(cat "$ROOT/config/comfyui.ref")"
if [[ ! -d "$TARGET" ]]; then
  git clone https://github.com/Comfy-Org/ComfyUI.git "$TARGET"
fi
if [[ -n "$(git -C "$TARGET" status --porcelain)" ]]; then
  echo 'ComfyUI has local changes; preserve them before setup.' >&2; exit 1
fi
git -C "$TARGET" fetch origin "$REF"
git -C "$TARGET" checkout --detach "$REF"
python3 -m venv --system-site-packages "$ROOT/runtime/venv"
PY="$ROOT/runtime/venv/bin/python"
# Keep the host CUDA torch stack fixed during dependency resolution.
python3 - <<'PYCODE' > "$ROOT/runtime/torch-constraints.txt"
import importlib.metadata as m
for package in ('torch','torchvision','torchaudio'):
    try: print(f'{package}=={m.version(package)}')
    except m.PackageNotFoundError: pass
PYCODE
"$PY" -m pip install -r "$TARGET/requirements.txt" -c "$ROOT/runtime/torch-constraints.txt"
"$PY" -c 'import torch; assert torch.cuda.is_available(); print(torch.ones(1,device="cuda"))'
"$PY" -m pip freeze > "$ROOT/runtime/installed-packages.txt"
echo 'Setup complete. Download models separately, then run bash scripts/start.sh.'
