import io
from threading import Lock

_lock = Lock()
_session = None

def remove_background(data):
    global _session
    from PIL import Image
    from rembg import remove, new_session
    with Image.open(io.BytesIO(data)) as image:
        if image.width * image.height > 16000000:
            raise ValueError("Image exceeds 16 megapixels")
        if image.format not in ("PNG", "JPEG", "WEBP"):
            raise ValueError("Unsupported image format")
        image.load()
        with _lock:
            if _session is None:
                _session = new_session("u2netp")
            output = remove(image.convert("RGB"), session=_session)
        result = io.BytesIO()
        output.save(result, format="PNG")
        return result.getvalue()
