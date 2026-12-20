import os
import httpx

def provider_status():
    return [{"id": "openai", "configured": bool(os.getenv("OPENAI_API_KEY")), "capabilities": ["image", "speech"]}]

async def generate_image(prompt: str, size: str):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("Provider is not configured")
    async with httpx.AsyncClient(timeout=180) as client:
        response = await client.post("https://api.openai.com/v1/images/generations", headers={"Authorization": f"Bearer {key}"}, json={"model": os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1"), "prompt": prompt, "size": size, "n": 1})
        response.raise_for_status()
        return response.json()

async def generate_speech(text: str, voice: str):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("Provider is not configured")
    async with httpx.AsyncClient(timeout=120) as client:
        response = await client.post("https://api.openai.com/v1/audio/speech", headers={"Authorization": f"Bearer {key}"}, json={"model": os.getenv("OPENAI_TTS_MODEL", "gpt-4o-mini-tts"), "input": text, "voice": voice, "response_format": "mp3"})
        response.raise_for_status()
        return response.content
