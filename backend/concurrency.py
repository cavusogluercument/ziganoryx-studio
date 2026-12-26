import asyncio
from starlette.responses import JSONResponse

class InferenceLimit:
    """Bound expensive HTTP requests per server process; reject excess work."""
    routes = {
        "/images/generate", "/speech/generate", "/content/generate",
        "/local/content/generate", "/local/images/generate",
        "/canvas/ai-edit", "/canvas/upscale", "/canvas/remove-background",
        "/motion/jobs", "/motion/image-jobs",
    }

    def __init__(self, app, limit=2):
        self.app = app
        self.slots = asyncio.Semaphore(limit)

    async def __call__(self, scope, receive, send):
        path = scope.get("path", "")
        root = scope.get("root_path", "").rstrip("/")
        if root and path.startswith(root + "/"):
            path = path[len(root):]
        if scope["type"] != "http" or scope["method"] != "POST" or path not in self.routes:
            return await self.app(scope, receive, send)
        if self.slots.locked():
            return await JSONResponse({"detail": "Inference capacity busy; retry later"}, status_code=429, headers={"Retry-After": "5"})(scope, receive, send)
        async with self.slots:
            await self.app(scope, receive, send)
