from fastapi import FastAPI

app = FastAPI(title='Ziganoryx Studio', version='0.1.0')

@app.get('/health')
def health():
    return {'status': 'ok', 'version': '0.1.0'}

@app.get('/modules')
def modules():
    return [{'id': name, 'status': 'planned'} for name in ['image', 'motion', 'canvas', 'voice', 'creator', 'library']]

from typing import Literal
from pydantic import BaseModel, Field
from fastapi import HTTPException
import httpx
from providers import provider_status, generate_image

class ImageRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    size: Literal["1024x1024", "1536x1024", "1024x1536"] = "1024x1024"

@app.get("/providers")
def providers():
    return provider_status()

@app.post("/images/generate")
async def images(request: ImageRequest):
    try:
        return await generate_image(request.prompt, request.size)
    except RuntimeError:
        raise HTTPException(503, "Image provider is not configured")
    except httpx.HTTPError:
        raise HTTPException(502, "Image provider request failed")

from local_ai import local_status

@app.get('/local/status')
async def local_services():
    return await local_status()

from fastapi.responses import Response
from providers import generate_speech

class SpeechRequest(BaseModel):
    text: str = Field(min_length=1, max_length=4000)
    voice: Literal["alloy", "nova", "onyx", "shimmer"] = "alloy"

@app.post("/speech/generate")
async def speech(request: SpeechRequest):
    try:
        audio = await generate_speech(request.text, request.voice)
        return Response(content=audio, media_type="audio/mpeg")
    except RuntimeError:
        raise HTTPException(503, "Speech provider is not configured")
    except httpx.HTTPError:
        raise HTTPException(502, "Speech provider request failed")

from providers import generate_content

class ContentRequest(BaseModel):
    platform: Literal["YouTube", "Instagram", "TikTok", "LinkedIn"]
    topic: str = Field(min_length=1, max_length=2000)
    audience: str = Field(default="", max_length=1000)

@app.post("/content/generate")
async def content_plan(request: ContentRequest):
    try:
        return await generate_content(request.platform, request.topic, request.audience)
    except RuntimeError:
        raise HTTPException(503, "Text provider is not configured")
    except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError):
        raise HTTPException(502, "Text provider request failed")

from local_ai import local_content

class LocalContentRequest(ContentRequest):
    model: str = Field(min_length=1, max_length=200)

@app.post("/local/content/generate")
async def local_content_plan(request: LocalContentRequest):
    try:
        return await local_content(request.platform, request.topic, request.audience, request.model)
    except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError):
        raise HTTPException(502, "Local model unavailable or invalid output")

from local_ai import local_image

@app.post("/local/images/generate")
async def local_image_generation(request: ImageRequest):
    try:
        return await local_image(request.prompt, request.size)
    except RuntimeError:
        raise HTTPException(503, "Local checkpoint not configured")
    except TimeoutError:
        raise HTTPException(504, "Local job timed out; it may still be running")
    except (httpx.HTTPError, ValueError, KeyError, IndexError, TypeError):
        raise HTTPException(502, "Local image workflow failed")

from database import list_projects, create_project, delete_project

class ProjectRequest(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    description: str = Field(default="", max_length=2000)

@app.get("/projects")
def projects():
    return list_projects()

@app.post("/projects", status_code=201)
def new_project(request: ProjectRequest):
    if not request.name.strip():
        raise HTTPException(422, "Project name is required")
    return create_project(request.name.strip(), request.description)

@app.delete("/projects/{project_id}", status_code=204)
def remove_project(project_id: str):
    if not delete_project(project_id):
        raise HTTPException(404, "Project not found")
    return Response(status_code=204)

from media import save_media, list_media, get_media, delete_media
from fastapi import Request

@app.get("/media")
def media_list():
    return list_media()

@app.post("/media", status_code=201)
async def media_upload(request: Request, name: str = "asset"):
    mime = request.headers.get("content-type", "").split(";")[0]
    if mime not in ("image/png", "image/jpeg", "audio/mpeg"):
        raise HTTPException(415, "Unsupported media type")
    data = bytearray()
    async for chunk in request.stream():
        if len(data) + len(chunk) > 20 * 1024 * 1024:
            raise HTTPException(413, "Media exceeds 20 MiB")
        data.extend(chunk)
    if not data or not name.strip() or len(name) > 200:
        raise HTTPException(422, "Invalid media")
    from security import valid_media_signature
    if not valid_media_signature(mime, data):
        raise HTTPException(415, "Media signature does not match declared type")
    from starlette.concurrency import run_in_threadpool
    return await run_in_threadpool(save_media, name.strip(), mime, bytes(data))

@app.get("/media/{media_id}")
def media_download(media_id: str):
    item = get_media(media_id)
    if not item:
        raise HTTPException(404, "Media not found")
    return Response(item["content"], media_type=item["mime"], headers={"X-Content-Type-Options": "nosniff", "Content-Disposition": "attachment"})

@app.delete("/media/{media_id}", status_code=204)
def media_remove(media_id: str):
    if not delete_media(media_id):
        raise HTTPException(404, "Media not found")
    return Response(status_code=204)

from history import record, recent
from time import monotonic
from starlette.concurrency import run_in_threadpool
import logging

_GENERATION_ROUTES = {"/images/generate": ("openai", "image"), "/speech/generate": ("openai", "speech"), "/content/generate": ("openai", "text"), "/local/content/generate": ("ollama", "text"), "/local/images/generate": ("comfyui", "image")}

@app.middleware("http")
async def generation_history(request: Request, call_next):
    path = request.scope.get("path", "")
    root = request.scope.get("root_path", "").rstrip("/")
    if root and path.startswith(root + "/"):
        path = path[len(root):]
    route = _GENERATION_ROUTES.get(path) if request.method == "POST" else None
    if not route:
        return await call_next(request)
    start = monotonic()
    status = "failed"
    try:
        response = await call_next(request)
        status = "succeeded" if 200 <= response.status_code < 300 else "failed"
        return response
    finally:
        try:
            await run_in_threadpool(record, *route, status, int((monotonic()-start)*1000))
        except Exception:
            logging.getLogger(__name__).exception("Generation history write failed")

@app.get("/history")
def generation_history_list():
    return recent()

from media import assign_project

class MediaProjectRequest(BaseModel):
    project_id: str | None = Field(default=None, max_length=100)

@app.put("/media/{media_id}/project", status_code=204)
def media_project(media_id: str, request: MediaProjectRequest):
    if not assign_project(media_id, request.project_id):
        raise HTTPException(404, "Media or project not found")
    return Response(status_code=204)

from history import analytics

@app.get("/analytics")
def generation_analytics():
    return analytics()

from motion import submit_motion, motion_status, motion_download

class MotionRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=4000)
    ratio: Literal["16:9","9:16","1:1"] = "16:9"
    duration: Literal[5,10] = 5
    camera: Literal["Static","Pan","Tilt","Dolly","Orbit"] = "Static"

@app.post("/motion/jobs", status_code=202)
async def motion_submit(request: MotionRequest):
    try:
        return await submit_motion(request.prompt, request.ratio, request.duration, request.camera)
    except RuntimeError:
        raise HTTPException(503, "Video workflow is not configured")
    except (ValueError, KeyError, OSError, httpx.HTTPError):
        raise HTTPException(502, "Video workflow submission failed")

@app.get("/motion/jobs/{job}")
async def motion_job(job: str):
    try:
        state = await motion_status(job)
        return {"status": state["status"]}
    except (ValueError, KeyError, httpx.HTTPError):
        raise HTTPException(502, "Video status unavailable")

@app.get("/motion/jobs/{job}/video")
async def motion_video(job: str):
    try:
        return Response(await motion_download(job), media_type="video/mp4", headers={"X-Content-Type-Options":"nosniff"})
    except (ValueError, KeyError, httpx.HTTPError):
        raise HTTPException(502, "Video unavailable")

@app.post("/motion/jobs/{job}/save", status_code=201)
async def motion_save(job: str):
    try:
        content = await motion_download(job)
        if len(content) > 20 * 1024 * 1024:
            raise HTTPException(413, "Video exceeds library limit of 20 MiB")
        return await run_in_threadpool(save_media, "Motion " + job, "video/mp4", content)
    except (ValueError, KeyError, httpx.HTTPError):
        raise HTTPException(502, "Video could not be saved")

from motion import submit_image_motion

@app.post("/motion/image-jobs", status_code=202)
async def motion_image_submit(request: Request, prompt: str):
    if not prompt.strip() or len(prompt) > 4000:
        raise HTTPException(422, "Invalid prompt")
    data = bytearray()
    async for chunk in request.stream():
        if len(data) + len(chunk) > 10 * 1024 * 1024:
            raise HTTPException(413, "Image exceeds 10 MiB")
        data.extend(chunk)
    if not data.startswith(bytes.fromhex("89504e470d0a1a0a")):
        raise HTTPException(415, "PNG required")
    try:
        return await submit_image_motion(bytes(data), prompt)
    except RuntimeError:
        raise HTTPException(503, "Image-to-video workflow is not configured")
    except (ValueError, KeyError, OSError, httpx.HTTPError):
        raise HTTPException(502, "Image-to-video submission failed")

from motion import video_profiles

@app.get("/motion/profiles")
def motion_profiles():
    return video_profiles()

from background import remove_background

@app.post("/canvas/remove-background")
async def canvas_remove_background(request: Request):
    data = bytearray()
    async for chunk in request.stream():
        if len(data) + len(chunk) > 10 * 1024 * 1024:
            raise HTTPException(413, "Image exceeds 10 MiB")
        data.extend(chunk)
    try:
        result = await run_in_threadpool(remove_background, bytes(data))
        return Response(result, media_type="image/png")
    except ImportError:
        raise HTTPException(503, "Install optional background removal dependencies")
    except (ValueError, OSError):
        raise HTTPException(422, "Invalid image or model unavailable")

from canvas_ai import edit_image
import base64
import binascii
import json

@app.post("/canvas/ai-edit")
async def canvas_ai_edit(request: Request):
    raw = bytearray()
    async for chunk in request.stream():
        if len(raw) + len(chunk) > 24 * 1024 * 1024:
            raise HTTPException(413, "Request too large")
        raw.extend(chunk)
    try:
        payload = json.loads(raw)
        prompt = payload["prompt"]
        if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > 4000:
            raise ValueError("Invalid prompt")
        image, mask = (base64.b64decode(payload[k], validate=True) for k in ("image", "mask"))
        if any(len(x)>8*1024*1024 or not x.startswith(bytes.fromhex("89504e470d0a1a0a")) for x in (image, mask)):
            raise ValueError("PNG inputs required, max 8 MiB each")
    except (ValueError, KeyError, TypeError, binascii.Error):
        raise HTTPException(422, "Invalid image edit request")
    try:
        return await edit_image(image, mask, prompt)
    except RuntimeError:
        raise HTTPException(503, "Image provider not configured")
    except httpx.HTTPError:
        raise HTTPException(502, "Image edit provider failed")

from upscale import upscale

@app.post("/canvas/upscale")
async def canvas_upscale(request: Request, factor: int = 2):
    if factor not in (2, 4):
        raise HTTPException(422, "Factor must be 2 or 4")
    data = bytearray()
    async for chunk in request.stream():
        if len(data) + len(chunk) > 10 * 1024 * 1024:
            raise HTTPException(413, "Image exceeds 10 MiB")
        data.extend(chunk)
    try:
        result = await run_in_threadpool(upscale, bytes(data), factor)
        return Response(result, media_type="image/png")
    except (ImportError, RuntimeError):
        raise HTTPException(503, "Install upscale dependencies and configure model")
    except (ValueError, OSError):
        raise HTTPException(422, "Invalid image or output size")
    except Exception:
        raise HTTPException(502, "Super resolution inference failed")

from fastapi.middleware.trustedhost import TrustedHostMiddleware
from security import LocalOriginMiddleware
app.add_middleware(LocalOriginMiddleware)
app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1", "[::1]", "testserver"])

from observability import RequestDiagnostics
from concurrency import InferenceLimit
app.add_middleware(InferenceLimit, limit=2)
app.add_middleware(RequestDiagnostics)
