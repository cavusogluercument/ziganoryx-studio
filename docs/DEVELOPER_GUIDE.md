# Developer guide

Use Python 3.12 and Node 22. From backend, create a virtual environment and install requirements.txt and requirements-dev.txt. Start `python -m uvicorn main:app --host 127.0.0.1 --port 8000 --no-access-log`. In a separate shell, from frontend, run `npm install` and `npm run dev`.

## Layout
- backend: FastAPI routes, provider adapters, SQLite storage, security and diagnostics.
- frontend: React TypeScript workspaces, Vite proxy and browser tests.
- desktop: Electron shell and Windows installer configuration.
- deploy: container application entry point.
- docs: architecture, screenshots and operational guides.

## Checks
Run `python -m pytest` from backend and `npm run build` from frontend. For browser checks, install Playwright in frontend using `npm install --no-save playwright` and `npx playwright install chromium`, start both servers, then run `node frontend/scripts/e2e.mjs` from the root. Screenshot capture uses `node frontend/scripts/screenshots.mjs`. Use a disposable database for browser tests. Never point tests at valuable personal data.

Run Docker smoke checks separately. Review CI logs before claiming a passing release. Optional AI dependencies and live inference need separate validation.
