import asyncio
import httpx

async def probe(url):
    try:
        async with httpx.AsyncClient(timeout=3, trust_env=False) as client:
            response = await client.get(url)
            response.raise_for_status()
            return {"available": True, "data": response.json()}
    except (httpx.HTTPError, ValueError):
        return {"available": False}

async def local_status():
    ollama, comfy = await asyncio.gather(probe("http://127.0.0.1:11434/api/tags"), probe("http://127.0.0.1:8188/system_stats"))
    return {"ollama": {"available": ollama["available"], "models": [m.get("name") for m in ollama.get("data", {}).get("models", [])]}, "comfyui": {"available": comfy["available"], "devices": [{"name": d.get("name"), "vram_total": d.get("vram_total")} for d in comfy.get("data", {}).get("devices", [])]}}

async def local_content(platform, topic, audience, model):
    import json
    async with httpx.AsyncClient(timeout=180, trust_env=False) as client:
        tags = await client.get("http://127.0.0.1:11434/api/tags")
        tags.raise_for_status()
        if model not in [m.get("name") for m in tags.json().get("models", [])]:
            raise ValueError("Model not installed")
        response = await client.post("http://127.0.0.1:11434/api/chat", json={"model": model, "stream": False, "format": "json", "messages": [{"role": "system", "content": "Return a JSON object with string fields title, script, description, hashtags, cover. Write in the language of the topic."}, {"role": "user", "content": json.dumps({"platform": platform, "topic": topic, "audience": audience}, ensure_ascii=False)}]})
        response.raise_for_status()
        data = json.loads(response.json()["message"]["content"])
        keys = ("title", "script", "description", "hashtags", "cover")
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) for k in keys):
            raise ValueError("Invalid model output")
        return {k: data[k] for k in keys}

async def local_image(prompt, size):
    import os, secrets, base64
    checkpoint = os.getenv("COMFYUI_CHECKPOINT")
    if not checkpoint:
        raise RuntimeError("COMFYUI_CHECKPOINT is not configured")
    width, height = map(int, size.split("x"))
    workflow = {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": checkpoint}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["1", 1]}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"text": "", "clip": ["1", 1]}},
        "4": {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": 1}},
        "5": {"class_type": "KSampler", "inputs": {"seed": secrets.randbelow(2**32), "steps": 20, "cfg": 7, "sampler_name": "euler", "scheduler": "normal", "denoise": 1, "model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0], "latent_image": ["4", 0]}},
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": "ziganoryx"}}}
    async with httpx.AsyncClient(base_url="http://127.0.0.1:8188", timeout=15, trust_env=False) as client:
        response = await client.post("/prompt", json={"prompt": workflow})
        response.raise_for_status()
        job = response.json()["prompt_id"]
        for _ in range(180):
            await asyncio.sleep(2)
            history = await client.get("/history/" + job)
            history.raise_for_status()
            record = history.json().get(job)
            if not record:
                continue
            images = record.get("outputs", {}).get("7", {}).get("images", [])
            if not images:
                raise ValueError("Workflow produced no image")
            item = images[0]
            result = await client.get("/view", params={k: item[k] for k in ("filename", "subfolder", "type")})
            result.raise_for_status()
            if not result.content.startswith(bytes.fromhex("89504e470d0a1a0a")):
                raise ValueError("Expected PNG output")
            return {"data": [{"b64_json": base64.b64encode(result.content).decode("ascii")}]}
        raise TimeoutError("Local image job timed out")
