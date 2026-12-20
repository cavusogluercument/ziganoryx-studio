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
