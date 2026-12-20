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
