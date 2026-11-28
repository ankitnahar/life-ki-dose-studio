#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT/runtime/ComfyUI"
exec "$ROOT/runtime/venv/bin/python" main.py --listen 127.0.0.1 --port 8188 "$@"
