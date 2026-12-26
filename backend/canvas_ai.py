import os
import httpx

async def edit_image(image: bytes, mask: bytes, prompt: str):
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        raise RuntimeError("Image provider not configured")
    async with httpx.AsyncClient(timeout=180) as client:
        response = await client.post("https://api.openai.com/v1/images/edits",
            headers={"Authorization": "Bearer " + key},
            data={"model": os.getenv("OPENAI_IMAGE_MODEL", "gpt-image-1"), "prompt": prompt, "size": "1024x1024"},
            files={"image": ("image.png", image, "image/png"), "mask": ("mask.png", mask, "image/png")})
        response.raise_for_status()
        return response.json()
