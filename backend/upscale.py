import io
import os
from threading import Lock

_lock = Lock()
_models = {}

def upscale(data, factor):
    from PIL import Image
    import cv2
    import numpy as np
    path = os.getenv("ZIGANORYX_ESPCN_X" + str(factor))
    if not path:
        raise RuntimeError("Super resolution model not configured")
    with Image.open(io.BytesIO(data)) as image:
        if image.format not in ("PNG", "JPEG", "WEBP") or image.width * image.height * factor**2 > 16000000:
            raise ValueError("Unsupported image or output exceeds 16 megapixels")
        rgba = image.convert("RGBA")
        rgb = np.asarray(rgba.convert("RGB"))
        with _lock:
            cached = _models.get(factor)
            if cached is None or cached[0] != path:
                engine = cv2.dnn_superres.DnnSuperResImpl_create()
                engine.readModel(path)
                engine.setModel("espcn", factor)
                _models[factor] = (path, engine)
            else:
                engine = cached[1]
            output = engine.upsample(cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
        result = Image.fromarray(cv2.cvtColor(output, cv2.COLOR_BGR2RGB))
        result.putalpha(rgba.getchannel("A").resize(result.size, Image.Resampling.LANCZOS))
        buffer = io.BytesIO()
        result.save(buffer, format="PNG")
        return buffer.getvalue()
