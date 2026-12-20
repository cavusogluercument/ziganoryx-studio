# Ziganoryx Studio

> Beyond the Peaks of Imagination.

An independent AI creative studio inspired by the Zigana mountains of the Black Sea region.

**Status: early development (v0.1.0).** Provider integrations and desktop builds are not yet implemented.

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

Overview and recent projects. Actual application screenshot pending implementation and capture.

### Image

Text to image and references. Actual application screenshot pending implementation and capture.

### Motion

Video generation. Actual application screenshot pending implementation and capture.

### Canvas

Image editing. Actual application screenshot pending implementation and capture.

### Voice

Speech and audio. Actual application screenshot pending implementation and capture.

### Creator

Content planning. Actual application screenshot pending implementation and capture.

### Library

Media assets. Actual application screenshot pending implementation and capture.

### Local AI

Local inference. Actual application screenshot pending implementation and capture.

### Settings

Provider configuration. Actual application screenshot pending implementation and capture.

## Quick start

```bash
cd backend
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Tests

```bash
cd backend
python -m pip install -r requirements-dev.txt
python -m pytest
```

## Architecture

See [Architecture](docs/ARCHITECTURE.md). The current backend exposes health and planned module endpoints. React, Tauri and AI provider integrations are planned.

## License

See the repository license file, if present.
