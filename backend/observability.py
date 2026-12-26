import logging
from time import monotonic
from uuid import uuid4
from starlette.responses import JSONResponse

logger = logging.getLogger("uvicorn.error")

class RequestDiagnostics:
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        request_id = uuid4().hex
        start = monotonic()
        status = 500
        started = False
        async def tracked_send(message):
            nonlocal status, started
            if message["type"] == "http.response.start":
                started = True
                status = message["status"]
                message["headers"] = list(message.get("headers", [])) + [(b"x-request-id", request_id.encode("ascii"))]
            await send(message)
        try:
            await self.app(scope, receive, tracked_send)
        except Exception as exc:
            logger.error("request_failed id=%s error_type=%s", request_id, type(exc).__name__)
            if started:
                raise
            await JSONResponse({"detail": "Internal server error", "request_id": request_id}, status_code=500)(scope, receive, tracked_send)
        finally:
            route = getattr(scope.get("route"), "path", "unmatched")
            logger.info("request id=%s method=%s route=%s status=%s duration_ms=%d", request_id, scope["method"], route, status, (monotonic()-start)*1000)
