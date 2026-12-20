"""Read-only NVIDIA and optional PyTorch diagnostics."""
import csv
import io
import json
import shutil
import subprocess

def gpu_status():
    result = {"nvidia_smi": False, "devices": [], "torch": {"installed": False, "cuda_available": False}}
    executable = shutil.which("nvidia-smi")
    if executable:
        try:
            output = subprocess.run([executable, "--query-gpu=name,driver_version,memory.total,memory.free", "--format=csv,noheader,nounits"], capture_output=True, text=True, timeout=5, check=True)
            result["devices"] = [{"name": row[0].strip(), "driver": row[1].strip(), "total_mib": int(row[2]), "free_mib": int(row[3])} for row in csv.reader(io.StringIO(output.stdout)) if len(row) == 4]
            result["nvidia_smi"] = True
        except (OSError, subprocess.SubprocessError, ValueError):
            pass
    try:
        import torch
        result["torch"] = {"installed": True, "version": str(torch.__version__), "cuda_available": torch.cuda.is_available(), "cuda_build": torch.version.cuda}
    except (ImportError, OSError, RuntimeError):
        pass
    return result

if __name__ == "__main__":
    print(json.dumps(gpu_status(), indent=2))
