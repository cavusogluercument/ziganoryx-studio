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
