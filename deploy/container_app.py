from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from starlette.middleware.trustedhost import TrustedHostMiddleware
from main import app as api
from pathlib import Path

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "[::1]", "testserver"])

@app.get("/health")
def health():
    return {"status": "ok"}

app.mount("/api", api)
app.mount("/", StaticFiles(directory=Path(__file__).parent / "web", html=True), name="studio")
