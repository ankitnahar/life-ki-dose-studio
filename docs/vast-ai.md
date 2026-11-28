# Vast.ai pilot and cost checklist

1. Choose **one** GPU on-demand for the first interactive session. Confirm the total instance price, not just per-GPU price. A multi-GPU listing may charge for all GPUs.
2. Select a trusted NVIDIA PyTorch/CUDA Linux template with SSH, Python 3.10+ and working GPU kernels. Run preflight before installing. RTX 5090/Blackwell support requires a compatible PyTorch/CUDA stack; don't assume an older template supports it.
3. Check allocated disk, available RAM, network speed, running/stopped disk rates, upload/download rates and host reliability. About 100 GB disk is an initial allowance for this ~25 GB model set, environment, and a small pilot; it is not guaranteed for every template. Never prepay for 300 GB solely because of an earlier estimate.
4. Run setup, download only required groups, then generate one image and one short clip. Log GPU model, resolution, frames, inference seconds and failures. No hourly rate or output speed is assumed in this repository.
5. Calculate total cost: compute rate × running hours + disk rate × allocated GB × retained hours (if quoted per GB-hour) + transfer charges + any taxes. Convert monthly disk quotes using the provider's billing convention, not an assumed exact conversion. Idle running time, setup and downloads also count.
6. Export approved references, LoRAs if created later, workflows, outputs and installed-packages.txt before destroying an instance. Public weights can be downloaded again; custom files need backups. Stopping preserves disk and may continue storage charges; destroy the instance and delete separately billed volumes only after backing up.

The setup does not create, rent, stop, delete, or pay for Vast resources. Pay the host through Vast, never put payment credentials or API tokens into git.

## Pilot acceptance
- One reference image is visually approved.
- One image-to-video clip loads and renders without memory errors.
- Character drift is reviewed, not assumed solved.
- Actual time and full billed cost are recorded.
- Decide whether a reference-conditioned image workflow/character LoRA is needed before a series.
