"""Print configuration readiness without exposing secret values."""
import json
import os
from pathlib import Path

def configuration_status():
    return {
        "cloud_key_present": bool(os.getenv("OPENAI_API_KEY", "").strip()),
        "image_model_present": bool(os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1").strip()),
        "text_model_present": bool(os.getenv("OPENAI_TEXT_MODEL", "gpt-4.1-mini").strip()),
        "speech_model_present": bool(os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts").strip()),
        "local_files": {name: bool(os.getenv(name)) and Path(os.environ[name]).is_file() for name in (
            "COMFYUI_VIDEO_WORKFLOW", "COMFYUI_I2V_WORKFLOW", "ZIGANORYX_ESPCN_X2", "ZIGANORYX_ESPCN_X4"
        )},
        "comfyui_checkpoint_present": bool(os.getenv("COMFYUI_CHECKPOINT", "").strip()),
    }

if __name__ == "__main__":
    print(json.dumps(configuration_status(), indent=2))
