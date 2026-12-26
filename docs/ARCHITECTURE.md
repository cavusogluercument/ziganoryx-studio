# Ziganoryx Studio architecture

## Runtime

- React, TypeScript and Vite render the browser interface.
- FastAPI serves the API; SQLite stores local projects, media metadata and history.
- Provider adapters connect cloud inference and optional local Ollama/ComfyUI services. Provider credentials stay in the backend process environment.
- Electron is an optional Windows desktop shell. Its installer does not bundle the FastAPI backend, Docker services or AI model weights; start the backend separately before opening the desktop app.
- Docker Compose runs the local web deployment. Host Ollama and ComfyUI services are not connected to Compose by default.

## Data flow

Browser or Electron shell → FastAPI routes → SQLite and media storage → provider adapters when generation is requested. The API returns generation status and stored results to the interface. Do not expose the single-user local API to an untrusted network.

## Modules

Dashboard, Image Studio, Motion Studio, Canvas Studio, Voice Studio, Creator Studio, Media Library, Local AI and Settings.

## Alpha validation gates

1. Run backend pytest, frontend TypeScript/Vite build, Docker smoke and browser E2E against the current commit.
2. Build the Windows NSIS installer and test install, launch and uninstall on a Windows machine with the backend running.
3. Test at least one live image provider and one local provider, including missing credentials, unavailable service, cancellation and failed generation.
4. Verify media persistence, backup and restore using a disposable database. Keep the installer explicitly marked as an unsigned alpha until these checks pass.

See [release audit](RELEASE_AUDIT.md) and [security policy](../SECURITY.md) for remaining limits.
