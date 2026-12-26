# Local GPU setup (Windows 11)

Use the native Windows launcher rather than Docker for the initial local AI setup. Install a supported NVIDIA driver from https://www.nvidia.com/Download/index.aspx and run nvidia-smi. Check the actual free VRAM before selecting a model.

## ComfyUI
Install ComfyUI from https://github.com/comfyanonymous/ComfyUI following its Windows instructions. Keep its server bound to 127.0.0.1:8188. Install trusted compatible checkpoint weights separately. Set COMFYUI_CHECKPOINT to the checkpoint filename in the studio launch shell. The built-in image workflow targets SDXL; video requires separately configured API-format workflows. Start with batch size one and modest resolutions. Video generation may exceed available VRAM.

## Ollama
Install from https://ollama.com/download and start the local service on 127.0.0.1:11434. Download a suitably small model using Ollama's documented commands. Select an installed model in the studio. Avoid running large image and language models concurrently on limited VRAM.

## PyTorch
Use the official selector at https://pytorch.org/get-started/locally/ for a CUDA build compatible with the driver and Python environment. Install in the relevant inference environment, not necessarily the studio backend. Run python backend/gpu_diagnostics.py from the repository root to inspect NVIDIA devices and the current interpreter's optional PyTorch installation. CUDA availability in that interpreter does not prove ComfyUI or Ollama is using the GPU.

No driver, model weights or CUDA packages are installed by this repository. No RTX 4060 benchmark or live GPU validation has been performed.
