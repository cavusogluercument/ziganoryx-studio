<p align="center"><img src="frontend/public/brand.svg" width="96" alt="Ziganoryx Studio logo"></p>

# Ziganoryx Studio

> Beyond the Peaks of Imagination.

An independent AI creative studio inspired by the Zigana mountains of the Black Sea region.

**Status: early development (v0.1.0).** A React application shell is available. Provider integrations and desktop builds are not yet implemented.

## Modules

| Module | Planned capability | Status |
|---|---|---|
| Dashboard | Overview and recent projects | Planned |
| Image | Text to image and references | Planned |
| Motion | Video generation | Planned |
| Canvas | Image editing | Planned |
| Voice | Speech and audio | Planned |
| Creator | Content planning | Planned |
| Library | Media assets | Planned |
| Local AI | Local inference | Planned |
| Settings | Provider configuration | Planned |

## Interface previews

### Dashboard

Overview and recent projects. Initial interface shell available; actual screenshot pending browser capture.

### Image

Text to image and references. Initial interface shell available; actual screenshot pending browser capture.

### Motion

Video generation. Initial interface shell available; actual screenshot pending browser capture.

### Canvas

Image editing. Initial interface shell available; actual screenshot pending browser capture.

### Voice

Speech and audio. Initial interface shell available; actual screenshot pending browser capture.

### Creator

Content planning. Initial interface shell available; actual screenshot pending browser capture.

### Library

Media assets. Initial interface shell available; actual screenshot pending browser capture.

### Local AI

Local inference. Initial interface shell available; actual screenshot pending browser capture.

### Settings

Provider configuration. Initial interface shell available; actual screenshot pending browser capture.

## Quick start

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Frontend

```bash
cd frontend
npm install
npm run dev
```

Open the local Vite URL shown in the terminal. All nine module routes are represented by interface views; generation is disabled until providers are integrated.

## Tests

```bash
cd backend
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Architecture

See [Architecture](docs/ARCHITECTURE.md). The current backend exposes health and planned module endpoints. The React shell is implemented in source; Tauri and AI provider integrations are planned.

## License

See the repository license file, if present.

## Image generation and local media library

The image workspace calls the local FastAPI backend. Set `OPENAI_API_KEY` in the backend process environment before starting it. Requests may incur charges. Generated PNGs are previewable and downloadable; the browser-local library retains up to 20 entries subject to storage quota. This is a local prototype, not a public deployment. Live provider calls and browser screenshots are not yet verified.

## Motion workspace

Prepare a video brief with scene prompt, aspect ratio, duration and camera movement. Export the brief as JSON. Video rendering is not connected yet.

## Canvas workspace

Local PNG/JPEG/WebP editing with rotation, brightness, contrast, grayscale, reset and PNG export. Files stay in the browser. Input limit: 20 MB; output dimensions capped at 4096 pixels per side. Cropping and AI editing are planned. Browser verification is pending.

## Voice workspace

Browser speech synthesis preview with system voice selection, speed, pitch, playback and stop controls. Voice availability and network behavior depend on the browser and OS. Audio file export and cloud voice providers are not implemented. Browser verification is pending.

## Creator workspace

Manual editorial planning for YouTube, Instagram, TikTok and LinkedIn. Edit topic, audience, title, script, description, hashtags and cover prompt; export as JSON. AI writing and social publishing are not connected. Browser verification is pending.

## Local AI diagnostics

Check Ollama on localhost:11434 and ComfyUI on localhost:8188 from the backend host. Lists installed Ollama models and ComfyUI-reported devices/VRAM when available. Installation, CUDA setup and inference are not automated. Verification on physical GPU hardware is pending.

## Settings

Persistent light/dark theme and backend provider configuration status. API secrets remain in backend environment variables. A configured key is not proof of successful authentication. Language selection and model switching are planned.

## Design system

Shared emerald/charcoal palette, responsive navigation, dashboard hero, accessible focus indicators, reduced-motion support and consistent form styling. Visual regression and accessibility audits remain pending.

## Cloud speech

Voice Studio also supports OpenAI speech generation through `/speech/generate`, with four voice choices, MP3 playback and download. Configure `OPENAI_API_KEY` and optionally `OPENAI_TTS_MODEL` in the backend environment. Audio is AI-generated; requests may incur charges. Live calls remain unverified. Do not expose this prototype publicly without authentication and rate limits.

## AI content drafts

Creator Studio can request editable editorial drafts through `/content/generate` using OpenAI. Configure `OPENAI_API_KEY` and optionally `OPENAI_TEXT_MODEL`. Generation replaces the current draft and may incur charges. Review generated content before publishing. Live provider calls are not verified.

## Local editorial generation

Creator Studio can select Ollama instead of OpenAI. Start Ollama on the backend host and install a compatible instruction model separately. Refresh installed models, select one, then generate a draft. Local inference uses hardware resources but does not call the OpenAI API. JSON output quality depends on the model. Physical hardware verification is pending.

## Local image generation

Image Studio supports a fixed ComfyUI checkpoint workflow on localhost:8188. Set `COMFYUI_CHECKPOINT` to an installed SDXL-compatible checkpoint filename. FLUX requires a separate workflow and is not supported by this adapter. Jobs are polled for up to approximately six minutes, excluding request latency; timeout does not cancel the remote job. GPU memory requirements depend on model and resolution. Live GPU verification is pending.

## Persistent projects

SQLite project metadata is stored in `data/studio.sqlite3` relative to the backend working directory (override with `ZIGANORYX_DB`). The API supports list, create and delete. This is a single-user local prototype; asset persistence and authentication are not implemented yet. Back up the database before deleting or moving it.

Dashboard includes a project manager for creating, listing, viewing metadata and deleting SQLite projects with confirmation. Creative assets are not yet linked to projects.

## Persistent media API

Media bytes and metadata are stored transactionally in SQLite BLOBs (20 MiB per asset). `/media` supports raw PNG, JPEG and MP3 upload and listing; `/media/{id}` supports download and deletion. MIME allowlisting is not full file validation. Frontend migration, project links, quotas and authentication are pending. Keep this prototype local.

Image and Voice Studio now attempt to save generated media to SQLite via the media API. Media Library lists, downloads and deletes persistent media; legacy browser images remain accessible separately. Automatic migration and persistent media thumbnails are pending. Failed saves retain the generated output for manual download.

## Generation history

The dashboard lists the latest 100 generation requests with engine, media kind, HTTP outcome, UTC timestamp and elapsed time. Prompts, exact model names and API keys are intentionally not recorded by this history component. History is best effort; a database write failure does not fail a generation. Retention limits and history deletion are pending.

## Project media links

Persistent assets can be assigned to one existing project or unassigned from Media Library. The PUT `/media/{id}/project` endpoint validates both records. Deleting a project leaves its media intact and displayed as unassigned. Automatic project selection during generation is pending.

## AI analytics

Dashboard metrics aggregate all recorded generation requests using GET `/analytics`: total, successful, failed, success rate, average latency and engine usage. Empty history shows zero counts and unavailable rates. No billing estimates are provided.

## Local video (experimental)

Set `COMFYUI_VIDEO_WORKFLOW` to an administrator-owned ComfyUI API-format workflow JSON file and `COMFYUI_VIDEO_PROMPT_NODE` to its text prompt node ID. Install the required video model and nodes separately. Motion Studio submits jobs, polls history and previews/downloads MP4 output (50 MiB limit). Duration, camera and ratio are prompt hints only. No bundled workflow, image-to-video, persistent video storage or verified GPU run yet. Keep the API local.

Motion Studio can explicitly save a completed MP4 job to persistent Media Library (20 MiB limit; larger videos up to 50 MiB can still be downloaded). Saved videos support existing project assignment and deletion. Repeated saves create separate assets. Image-to-video and model selection remain pending.

## Experimental image-to-video

Configure `COMFYUI_I2V_WORKFLOW`, `COMFYUI_I2V_PROMPT_NODE`, and `COMFYUI_I2V_IMAGE_NODE` with a trusted API-format workflow and compatible installed nodes. Motion Studio accepts a PNG up to 10 MiB and submits it to ComfyUI. Existing polling and MP4 download/save apply. PNG signature checking is not full decoding validation. Uploaded inputs remain in ComfyUI storage; prompts are passed in the request URL and may appear in access logs. No bundled model or verified GPU run yet.

### Video workflow profiles

GET `/motion/profiles` checks the two administrator-configured workflow files and expected input nodes. Optional `COMFYUI_VIDEO_LABEL` and `COMFYUI_I2V_LABEL` identify the workflows in the UI. Configuration checks do not verify installed checkpoints, GPU compatibility or inference. One workflow per mode is supported; switching among multiple models within a mode is not yet implemented.

## Canvas Studio editing

Canvas supports proportional center crop (25–100%), output scale (25–200%, capped at 4096 pixels on the longest side), horizontal flip, rotation, brightness, contrast, grayscale and PNG export to the persistent media library. Editing runs in the browser. Arbitrary crop rectangles, layers, undo and AI editing remain pending.

### Canvas edit history

Undo and redo retain up to 50 previous parameter states in memory. New edits discard redo states; reset is undoable; loading another image clears history. Slider changes are recorded individually. History is not persisted across sessions and does not reverse saved media.

### Canvas overlay layers

Add up to five centered image overlays (2 MiB and 16 megapixels per layer). Visibility, opacity, ordering and removal are included in undo/redo. Export flattens the composition to PNG. Base-image adjustments do not affect overlays. Independent positioning, masks, blend modes and editable project persistence are pending.

### AI background removal (optional)

From backend install `pip install -r requirements-background.txt`. The CPU rembg U2NetP model may download weights on first use. Canvas sends the flattened PNG (10 MiB / 16 megapixel limits) to the local backend and saves the transparent result as a separate media asset. Original canvas remains unchanged. No GPU acceleration or live inference verification yet.

### Experimental AI inpainting and outpainting

Canvas AI uses OpenAI image edits with a rectangular transparent mask or centered expanded border, 1024×1024 output, and a configured `OPENAI_API_KEY`. Image and prompt leave the local machine; provider charges may apply. Results are separate media assets. Mask coordinates refer to the square output, not the original image. No brush mask, local inference, full PNG decoding validation or verified provider run yet.

### Local AI super resolution

Install `pip install -r requirements-upscale.txt` from backend. Configure `ZIGANORYX_ESPCN_X2` and/or `ZIGANORYX_ESPCN_X4` with trusted matching ESPCN TensorFlow `.pb` model files. Models are not bundled or downloaded automatically. CPU inference supports 2× and 4×, up to 16 megapixels output and 10 MiB input. Alpha is resized using Lanczos rather than neural inference. Output is a separate PNG asset; GPU and live inference remain unverified.

### Professional Canvas controls

Saturation, sepia, blur and bottom-centered text/watermark with adjustable font size are included in edit history and flattened PNG exports. Ctrl/Cmd+Z undoes, Ctrl/Cmd+Shift+Z or Ctrl/Cmd+Y redoes outside editable fields. Filters affect the base image; text is drawn above overlays. Independent layer positioning and advanced typography remain pending.

## Real application screenshots

The [Capture studio screenshots workflow](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/screenshots.yml) builds the frontend, starts the local backend and captures all nine module views using Chromium at 1440×1000. Successful runs publish PNG files to [docs/screenshots](docs/screenshots/) and attach a downloadable artifact. Screenshots show the actual application without configured paid providers or fabricated generation results. Publication requires Actions write permissions and a successful build.

## Studio screenshot gallery

[Download the verified first screenshot capture (9 PNG files)](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50573542025/artifacts/17344805417).

### Dashboard

![Dashboard](docs/screenshots/01-dashboard.png)

### Image Studio

![Image Studio](docs/screenshots/02-image-studio.png)

### Motion Studio

![Motion Studio](docs/screenshots/03-motion-studio.png)

### Canvas Studio

![Canvas Studio](docs/screenshots/04-canvas-studio.png)

### Voice Studio

![Voice Studio](docs/screenshots/05-voice-studio.png)

### Creator Studio

![Creator Studio](docs/screenshots/06-creator-studio.png)

### Media Library

![Media Library](docs/screenshots/07-media-library.png)

### Local AI

![Local AI](docs/screenshots/08-local-ai.png)

### Settings

![Settings](docs/screenshots/09-settings.png)

### Local security boundary

The API is intended for loopback-only single-user use. Host and browser mutation Origin checks restrict the default local ports 5173 and 8000; custom deployments need explicit configuration changes. Media uploads check basic file signatures, not complete decoding or malware scanning. These controls are not authentication; do not expose the backend to the internet. Responses disable caching and MIME sniffing.

### Database backup and recovery

From `backend`, run `python backup.py` to create a timestamped SQLite snapshot under `data/backups`. Verify a snapshot with `python backup.py --source PATH --verify`. For manual recovery, stop the backend, preserve the current database and any WAL/SHM sidecars separately, verify the snapshot, then copy it to the configured database path before restarting. Backups contain media and project data; protect them as private files. No automatic scheduling, retention or restore UI is implemented. Project deletion now removes link rows without deleting media; pre-existing orphan links are not migrated automatically.

### Request diagnostics

The API adds a unique `X-Request-ID` to responses and logs route templates, method, status and duration via the Uvicorn error logger. Unexpected errors before response start return a generic 500 and correlation ID. This middleware does not log bodies, query strings or API keys. Disable Uvicorn's separate access log with `--no-access-log` to avoid query-string logging. Logs currently go to the server console; persistent rotation and a diagnostics UI are not implemented.

### Performance controls

Local ESPCN models are cached per scale (up to two models per process); changing the model path reloads that scale. Expensive HTTP inference routes admit at most two simultaneous requests per process, returning 429 with Retry-After when busy. This does not limit queued or detached ComfyUI jobs, nor provide a distributed rate limiter. Generation history has a timestamp index. No measured speedup or GPU benchmark is claimed; ESPCN remains CPU-based.

## Windows quick start

Install Python 3.12 and Node.js 22, clone the repository, then run `powershell -ExecutionPolicy Bypass -File .\\start-studio.ps1` from its root. The launcher creates a backend virtual environment, installs core dependencies, starts both loopback servers, checks readiness, and opens the browser. Press Enter in the launcher to stop its processes. Set provider keys in the parent shell before launch. Optional AI models and dependencies are not installed automatically. Windows runtime verification is pending.

## Docker local deployment

Build with `docker build -t ziganoryx-studio:local .` and run with `docker run --rm -p 127.0.0.1:8000:8000 -v ziganoryx-data:/data ziganoryx-studio:local`. Open http://127.0.0.1:8000. The image serves the compiled frontend and API from one port and runs as a non-root user. Pass cloud provider credentials through runtime environment variables, never build arguments. Local ComfyUI/Ollama loopback endpoints inside the container do not reach host services; GPU and host integration are not yet supported. Docker build and runtime verification are pending. Do not publish the port on public interfaces.

### Docker Compose

Run `docker compose up --build -d --wait` from the repository root, then open http://127.0.0.1:8000. Use `docker compose ps` for status, `docker compose logs -f studio` for logs and `docker compose down` to stop. The named volume preserves project and media data; `docker compose down -v` deletes that data. Cloud credentials are inherited from the shell or a private root `.env` file. Never commit credentials. Compose currently runs only the studio service, not GPU inference engines. Docker smoke tests are configured in GitHub Actions; results pending.

### Environment configuration

For Compose, copy `.env.example` to `.env` and edit privately. Native Windows launch inherits process environment variables; it does not parse `.env`. Run `python backend/config_check.py` in that same shell to inspect redacted readiness flags. For a running Compose container use `docker compose exec studio python config_check.py`. These checks verify presence and local file existence only, not provider credentials or model compatibility. Keep secrets outside Git; local data, environment variants and common model weights are ignored.

### Local GPU diagnostics

Run `python backend/gpu_diagnostics.py` for NVIDIA driver and VRAM diagnostics and optional PyTorch CUDA detection. See [Local GPU setup](docs/LOCAL_GPU.md) for native Windows ComfyUI and Ollama configuration. The script is read-only; no GPU software is installed automatically. Live RTX 4060 testing remains pending.

### Desktop preview

Start the Compose deployment first (`docker compose up --build -d --wait`). Then run `cd desktop`, `npm install`, and `npm start`. The Electron shell opens the local studio at port 8000 in a dedicated window, with Node integration disabled, sandbox enabled and external navigation blocked. This is a desktop preview, not a standalone backend or installer. Desktop runtime and media permission behavior remain unverified.

### Windows installer preview

On Windows, run `npm install` and `npm run dist:win` inside `desktop` to build an x64 NSIS installer in `desktop/release`. The Windows installer workflow also uploads the EXE as an Actions artifact when successful. It installs the Electron shell and creates shortcuts, not Docker, the backend or AI models. Start the Compose studio separately before launching. Preview installers are unsigned; Windows may show a reputation warning. Build and installation validation are pending.

### Distribution verification

Verified CI runs: [backend and frontend](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574023881), [Docker smoke](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574237813), [core dependency audit](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574071720). The first E2E run failed on a missing Playwright API base URL; a correction was committed and requires a fresh passing run. Windows installer and live GPU validation remain pending. These checks do not establish production security or optional dependency safety.

See [Brand identity](docs/BRAND.md) for the studio mark and palette.

### Workspace design

The shared studio shell includes branded navigation, responsive panels, light/dark color schemes, keyboard focus, current-page semantics and reduced-motion styling. Updated browser captures and accessibility validation remain pending.
