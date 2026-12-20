import os
import json
import asyncio
from pathlib import Path
from uuid import UUID
import httpx

BASE = "http://127.0.0.1:8188"

async def submit_motion(prompt, ratio, duration, camera):
    path = os.getenv("COMFYUI_VIDEO_WORKFLOW")
    node = os.getenv("COMFYUI_VIDEO_PROMPT_NODE")
    if not path or not node:
        raise RuntimeError("Video workflow is not configured")
    workflow = json.loads(Path(path).read_text(encoding="utf-8"))
    inputs = workflow[node]["inputs"]
    if not isinstance(inputs.get("text"), str):
        raise ValueError("Configured prompt node must have a text input")
    inputs["text"] = f"{prompt}\nCamera: {camera}. Desired aspect ratio: {ratio}. Desired duration: {duration} seconds."
    async with httpx.AsyncClient(base_url=BASE, timeout=20, trust_env=False) as client:
        response = await client.post("/prompt", json={"prompt": workflow})
        response.raise_for_status()
        return {"id": str(UUID(response.json()["prompt_id"]))}

async def motion_status(job):
    job = str(UUID(job))
    async with httpx.AsyncClient(base_url=BASE, timeout=20, trust_env=False) as client:
        response = await client.get("/history/" + job)
        response.raise_for_status()
        record = response.json().get(job)
        if not record:
            return {"status": "pending"}
        if record.get("status", {}).get("status_str") == "error":
            return {"status": "failed"}
        for output in record.get("outputs", {}).values():
            for key in ("gifs", "videos", "images"):
                for item in output.get(key, []):
                    if item.get("filename", "").lower().endswith(".mp4") and item.get("type") == "output":
                        return {"status": "ready", "file": {k: item[k] for k in ("filename", "subfolder", "type")}}
        return {"status": "failed"}

async def motion_download(job):
    state = await motion_status(job)
    if state["status"] != "ready":
        raise ValueError("Video is not ready")
    async with httpx.AsyncClient(base_url=BASE, timeout=60, trust_env=False) as client:
        async with client.stream("GET", "/view", params=state["file"]) as response:
            response.raise_for_status()
            data = bytearray()
            async for chunk in response.aiter_bytes():
                if len(data) + len(chunk) > 50 * 1024 * 1024:
                    raise ValueError("Video exceeds 50 MiB")
                data.extend(chunk)
            if len(data) < 12 or data[4:8] != b"ftyp":
                raise ValueError("Expected MP4")
            return bytes(data)


async def submit_image_motion(image, prompt):
    path = os.getenv("COMFYUI_I2V_WORKFLOW")
    prompt_node = os.getenv("COMFYUI_I2V_PROMPT_NODE")
    image_node = os.getenv("COMFYUI_I2V_IMAGE_NODE")
    if not all((path, prompt_node, image_node)):
        raise RuntimeError("Image-to-video workflow is not configured")
    workflow = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(workflow[prompt_node]["inputs"].get("text"), str) or not isinstance(workflow[image_node]["inputs"].get("image"), str):
        raise ValueError("Invalid workflow node configuration")
    from uuid import uuid4
    filename = str(uuid4()) + ".png"
    async with httpx.AsyncClient(base_url=BASE, timeout=30, trust_env=False) as client:
        upload = await client.post("/upload/image", files={"image": (filename, image, "image/png")}, data={"type":"input","overwrite":"false"})
        upload.raise_for_status()
        item = upload.json()
        workflow[image_node]["inputs"]["image"] = "/".join(filter(None, (item.get("subfolder"), item["name"])))
        workflow[prompt_node]["inputs"]["text"] = prompt
        response = await client.post("/prompt", json={"prompt":workflow})
        response.raise_for_status()
        return {"id":str(UUID(response.json()["prompt_id"]))}


def video_profiles():
    profiles = []
    for mode, prefix, required in (("text-to-video", "COMFYUI_VIDEO", ("PROMPT_NODE",)), ("image-to-video", "COMFYUI_I2V", ("PROMPT_NODE","IMAGE_NODE"))):
        configured = False
        try:
            workflow = json.loads(Path(os.environ[prefix+"_WORKFLOW"]).read_text(encoding="utf-8"))
            configured = all(isinstance(workflow[os.environ[prefix+"_"+key]]["inputs"].get("image" if key=="IMAGE_NODE" else "text"), str) for key in required)
        except (OSError, ValueError, KeyError, TypeError):
            pass
        profiles.append({"id":mode,"label":os.getenv(prefix+"_LABEL",mode)[:100],"configured":configured})
    return profiles
