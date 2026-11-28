#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
nvidia-smi --query-gpu=name,memory.total,driver_version --format=csv
printf '\nDisk available at project directory:\n'
df -h "$ROOT"
python3 - <<'PYCODE'
import torch
print('PyTorch:',torch.__version__,'CUDA build:',torch.version.cuda)
assert torch.cuda.is_available(), 'CUDA unavailable'
print('Compiled GPU architectures:',torch.cuda.get_arch_list())
x=torch.ones((16,16),device='cuda'); print('CUDA matrix smoke check:',(x@x).sum().item())
PYCODE
