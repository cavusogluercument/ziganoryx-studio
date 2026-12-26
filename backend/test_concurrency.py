import asyncio
from concurrency import InferenceLimit

def test_mounted_inference_rejects_when_busy():
    async def run():
        async def downstream(scope, receive, send):
            raise AssertionError("Busy inference must not reach downstream")
        middleware = InferenceLimit(downstream, limit=1)
        await middleware.slots.acquire()
        messages = []
        async def send(message):
            messages.append(message)
        async def receive():
            return {"type": "http.request", "body": b""}
        try:
            await middleware({"type": "http", "method": "POST", "path": "/api/images/generate", "root_path": "/api"}, receive, send)
            assert messages[0]["status"] == 429
        finally:
            middleware.slots.release()
    asyncio.run(run())
