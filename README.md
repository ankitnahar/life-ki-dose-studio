# Life Ki Dose Studio
Self-hosted ComfyUI starter for character images and short image-to-video story scenes on a rented NVIDIA GPU. ComfyUI is free software; GPU time, disk, and network traffic are paid to your host.

## Current scope
- Pinned ComfyUI installation using the CUDA PyTorch already provided by the host.
- Opt-in, revision-pinned and SHA-256-verified SDXL and Wan 2.2 TI2V-5B model downloads.
- Native-node SDXL reference-image API prompt and an official Wan 2.2 browser workflow.
- Character/story planning template and cost controls.

This is a starter, not an automatic finished-video service. Same-character reference conditioning/LoRA training, lip sync, voice/music synthesis and final editing are not installed here. Repeating a description or seed does **not** guarantee character identity.

## Before spending money
Read [Vast.ai guide](docs/vast-ai.md) and [model/licence notes](docs/models.md). Choose one NVIDIA GPU, a compatible PyTorch/CUDA Linux template, Python 3.10+ and SSH access. A 24–32 GB GPU is a pilot target, not a performance guarantee. RTX 5090 requires a working Blackwell-compatible torch/CUDA build. Start with about 100 GB disk for this limited set if available; budget more for outputs or additional models. No 300 GB allocation is required by these scripts.

## On the rented machine
```bash
git clone https://github.com/ankitnahar/life-ki-dose-studio.git
cd life-ki-dose-studio
bash scripts/preflight.sh
bash scripts/setup.sh
python3 scripts/download_models.py all
```
The last command prints a plan only (~25.08 GB weights). Once the model terms and host charges are understood:
```bash
python3 scripts/download_models.py image --download
# Optional: add the video workflow's weights
python3 scripts/download_models.py video --download
bash scripts/start.sh
```
Setup and downloads consume paid instance time; they do not rent anything automatically. Dependencies require internet; Ubuntu may need `git` and `python3-venv` installed first. Dependency conflicts stop setup rather than replacing the host's torch build.

## Open ComfyUI
Default binding is localhost:8188. On a computer with SSH, use the host and port shown by Vast:
```bash
ssh -p YOUR_SSH_PORT -L 8188:127.0.0.1:8188 root@YOUR_HOST
```
Then open http://localhost:8188 in that computer's browser. For phone-only access, choose a template with an **authenticated HTTPS proxy** and follow its port mapping instructions; use `bash scripts/start.sh --listen 0.0.0.0` only behind that protected proxy. Bare ComfyUI has no built-in login; do not expose its port publicly without protection. Existing ComfyUI templates may run a second server: stop it or reuse it deliberately rather than mixing installations.

## Generate a pilot
1. With ComfyUI running, execute `python3 scripts/queue_image.py` in another terminal. The included prompt makes a reference image, not guaranteed matching scenes. Edit its prompt/seed in `workflows/sdxl-reference-api.json`. API JSON is for the submit script, not the browser canvas.
2. Approve a character reference and record its details using [the story template](examples/story-plan.md).
3. In the browser, drag in `workflows/wan22-5b.json`. It is the official upstream workflow. Upload the approved image to its Load Image node and inspect the image-to-video controls. Check loaded filenames, resolution, frame count and Save Video output before queuing. Start with one short clip; reduce dimensions/frame count or use supported offloading if memory is insufficient. Output may be silent.
4. Download output from the UI or `runtime/ComfyUI/output/`. Compare appearance, motion, runtime and cost before producing more scenes.

## Validation
Local syntax/JSON checks and upstream file metadata were checked during preparation. No CUDA installation, model inference, character consistency, output quality, rendering time or cost per clip has been verified on a rented GPU yet. The pinned upstream Wan workflow may need version adjustment after the first GPU smoke test.

No model weights, secrets, personal recordings or generated media belong in this public repository. Runtime files are ignored by git. Upstream software/model licences apply independently.
