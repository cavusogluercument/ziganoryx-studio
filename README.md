<p align="center"><img src="frontend/public/brand.svg" width="100" alt="Ziganoryx Studio logo"></p>

# Ziganoryx Studio

> Beyond the Peaks of Imagination.

An independent local-first AI creative workspace inspired by the Zigana mountains and the Black Sea.

[![CI](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/ci.yml/badge.svg)](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/ci.yml)
[![Docker](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/docker.yml/badge.svg)](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/docker.yml)
[![Screenshots](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/screenshots.yml/badge.svg)](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/screenshots.yml)

**v0.1.0 · Alpha preview · Single-user local deployment.** Live AI generation and desktop installation are not fully validated.

## Creative workspace

| Module | Capability |
|---|---|
| Dashboard | Projects, history and analytics |
| Image Studio | OpenAI and experimental ComfyUI image generation |
| Motion Studio | Experimental ComfyUI text/image-to-video |
| Canvas Studio | Browser editing, optional AI editing and enhancement |
| Voice Studio | Browser speech and cloud MP3 generation |
| Creator Studio | Editorial planning and AI draft adapters |
| Media Library | Persistent media and project assignment |
| Local AI | Ollama and ComfyUI diagnostics |
| Settings | Theme and provider status |

## Quick start

Clone the repository and run from its root with Docker Compose installed:

```bash
docker compose up --build -d --wait
```

Open http://127.0.0.1:8000. Stop with `docker compose down` (do not add `-v` unless deleting stored data is intended).

For native Windows development, install Python 3.12 and Node.js 22, then run `powershell -ExecutionPolicy Bypass -File .\\start-studio.ps1`. Native launch is recommended for local AI services.

Copy `.env.example` to a private `.env` for Compose cloud configuration. Native launch uses shell environment variables. Cloud calls may incur charges. Never commit API keys.

## Studio screenshot gallery

Real Chromium captures of the running application. The original nine dark-theme screenshots were published successfully; the updated dual-theme capture and publication passed in [run 50574943395](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574943395). [Capture workflow](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/screenshots.yml) · [Screenshot directory](docs/screenshots/)

### Dashboard

![Dashboard](docs/screenshots/01-dashboard.png)

[Light theme](docs/screenshots/01-dashboard-light.png)

### Image Studio

![Image Studio](docs/screenshots/02-image-studio.png)

[Light theme](docs/screenshots/02-image-studio-light.png)

### Motion Studio

![Motion Studio](docs/screenshots/03-motion-studio.png)

[Light theme](docs/screenshots/03-motion-studio-light.png)

### Canvas Studio

![Canvas Studio](docs/screenshots/04-canvas-studio.png)

[Light theme](docs/screenshots/04-canvas-studio-light.png)

### Voice Studio

![Voice Studio](docs/screenshots/05-voice-studio.png)

[Light theme](docs/screenshots/05-voice-studio-light.png)

### Creator Studio

![Creator Studio](docs/screenshots/06-creator-studio.png)

[Light theme](docs/screenshots/06-creator-studio-light.png)

### Media Library

![Media Library](docs/screenshots/07-media-library.png)

[Light theme](docs/screenshots/07-media-library-light.png)

### Local AI

![Local AI](docs/screenshots/08-local-ai.png)

[Light theme](docs/screenshots/08-local-ai-light.png)

### Settings

![Settings](docs/screenshots/09-settings.png)

[Light theme](docs/screenshots/09-settings-light.png)

## Architecture

React / TypeScript / Vite → FastAPI → SQLite and provider adapters. Electron provides an optional desktop shell. See [architecture](docs/ARCHITECTURE.md), [feature history](docs/FEATURE_HISTORY.md), [GPU setup](docs/LOCAL_GPU.md) and [brand guide](docs/BRAND.md).

## Desktop and installer

Start Compose, then run `npm install` and `npm start` in `desktop`. Build the unsigned Windows x64 shell installer with `npm run dist:win`. [Installer workflow](https://github.com/cavusogluercument/ziganoryx-studio/actions/workflows/windows-installer.yml). Docker/backend and AI models are not included in the installer.

## Verification and security

Verified earlier runs: [CI](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574023881), [Docker smoke](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574237813), [core dependency audit](https://github.com/cavusogluercument/ziganoryx-studio/actions/runs/50574071720). Latest changes, E2E, installer and GPU runs require verification. Keep the API on loopback; no multi-user authentication. See [security policy](SECURITY.md).

## Operations

### Database backup and recovery

From `backend`, run `python backup.py` to create a timestamped SQLite snapshot under `data/backups`. Verify a snapshot with `python backup.py --source PATH --verify`. For manual recovery, stop the backend, preserve the current database and any WAL/SHM sidecars separately, verify the snapshot, then copy it to the configured database path before restarting. Backups contain media and project data; protect them as private files. No automatic scheduling, retention or restore UI is implemented. Project deletion now removes link rows without deleting media; pre-existing orphan links are not migrated automatically.

### Request diagnostics

The API adds a unique `X-Request-ID` to responses and logs route templates, method, status and duration via the Uvicorn error logger. Unexpected errors before response start return a generic 500 and correlation ID. This middleware does not log bodies, query strings or API keys. Disable Uvicorn's separate access log with `--no-access-log` to avoid query-string logging. Logs currently go to the server console; persistent rotation and a diagnostics UI are not implemented.

### Performance controls

Local ESPCN models are cached per scale (up to two models per process); changing the model path reloads that scale. Expensive HTTP inference routes admit at most two simultaneous requests per process, returning 429 with Retry-After when busy. This does not limit queued or detached ComfyUI jobs, nor provide a distributed rate limiter. Generation history has a timestamp index. No measured speedup or GPU benchmark is claimed; ESPCN remains CPU-based.


For configuration readiness run `python backend/config_check.py`; for GPU diagnostics run `python backend/gpu_diagnostics.py`. Compose does not currently connect to host Ollama or ComfyUI.

## Documentation

- [User guide](docs/USER_GUIDE.md)
- [Developer guide](docs/DEVELOPER_GUIDE.md)
- [API reference](docs/API.md)
- [Troubleshooting](docs/TROUBLESHOOTING.md)
- [Contributing](CONTRIBUTING.md)

## Product and launch materials

[Product overview](docs/PRODUCT_OVERVIEW.md) · [Alpha launch kit](docs/LAUNCH.md) · [Brand identity](docs/BRAND.md)

## Release

[Changelog](CHANGELOG.md) · [Releases](https://github.com/cavusogluercument/ziganoryx-studio/releases) · [Release audit](docs/RELEASE_AUDIT.md). The alpha installer is unsigned and requires a separately running Compose backend.
