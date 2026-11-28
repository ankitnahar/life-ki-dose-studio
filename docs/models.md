# Models, licences and provenance

The machine downloads weights from original publisher/Comfy-Org repositories. `config/models.json` pins repository revisions, expected byte counts and SHA-256 values read from Hugging Face LFS metadata. Downloads are manual, verified, and restart incomplete files on retry; the scripts do not download all revisions or entire repositories.

| Group | Contents | Decimal size |
|---|---|---|
| image | SDXL base 1.0 checkpoint | 6.94 GB |
| video | Wan 2.2 TI2V-5B, UMT5 text encoder, Wan 2.2 VAE | 18.14 GB |
| all | All above | 25.08 GB |

SDXL: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0 — CreativeML Open RAIL++-M; commercial use is subject to its terms/restrictions.
Wan weights: https://huggingface.co/Comfy-Org/Wan-2.2 — check that model card and original https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B (Apache-2.0) plus component-specific notices. Do not assume an upstream licence eliminates all rights issues in inputs/outputs.
ComfyUI: https://github.com/Comfy-Org/ComfyUI — GPL-3.0; its licence remains applicable.
Wan workflow: https://github.com/Comfy-Org/workflow_templates — source revision/path in workflows/SOURCE.txt. Upstream licensing applies to the vendored JSON; this repository does not relicense it.

There are no paid API nodes or automatically installed custom-node plugins. SDXL's basic workflow does not implement IP-Adapter/InstantID or character LoRA training. These need a separately selected and validated workflow. ACE-Step audio is a future extension, not included or advertised as working here.
