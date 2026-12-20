from starlette.responses import JSONResponse

def valid_media_signature(mime, data):
    if mime == "image/png":
        return data.startswith(bytes.fromhex("89504e470d0a1a0a"))
    if mime == "image/jpeg":
        return data.startswith(bytes.fromhex("ffd8ff"))
    if mime == "audio/mpeg":
        return data.startswith(b"ID3") or (len(data) >= 2 and data[0] == 255 and data[1] & 224 == 224)
    return False

class LocalOriginMiddleware:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        headers = dict(scope.get("headers", []))
        origin = headers.get(b"origin")
        if scope["method"] not in ("GET", "HEAD", "OPTIONS") and origin is not None and origin not in (
            b"http://localhost:5173", b"http://127.0.0.1:5173",
            b"http://localhost:8000", b"http://127.0.0.1:8000",
        ):
            return await JSONResponse({"detail": "Untrusted origin"}, status_code=403)(scope, receive, send)
        async def secure_send(message):
            if message["type"] == "http.response.start":
                message["headers"] = list(message.get("headers", [])) + [(b"x-content-type-options", b"nosniff"), (b"referrer-policy", b"no-referrer"), (b"cache-control", b"no-store")]
            await send(message)
        await self.app(scope, receive, secure_send)
