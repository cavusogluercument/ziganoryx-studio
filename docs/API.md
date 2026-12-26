# API reference

The running native backend exposes interactive OpenAPI documentation at http://127.0.0.1:8000/docs and the schema at /openapi.json. In Compose the backend is mounted under /api, so use http://127.0.0.1:8000/api/docs. The generated schema is authoritative for request bodies and response types.

| Area | Routes |
|---|---|
| Health | GET /health |
| Providers | GET /providers, GET /local/status |
| Image | POST /images/generate, POST /local/images/generate |
| Voice | POST /speech/generate |
| Creator | POST /content/generate, POST /local/content/generate |
| Motion | GET /motion/profiles, POST /motion/jobs, POST /motion/image-jobs, GET /motion/jobs/{job}, GET /motion/jobs/{job}/video, POST /motion/jobs/{job}/save |
| Canvas | POST /canvas/ai-edit, POST /canvas/upscale, POST /canvas/remove-background |
| Projects | GET/POST /projects, DELETE /projects/{project_id} |
| Media | GET/POST /media, GET/DELETE /media/{media_id}, PUT /media/{media_id}/project |
| Metrics | GET /history, GET /analytics |

Example native health check: `curl http://127.0.0.1:8000/health`. For Compose use /api/health. Provider errors and validation failures must be handled by clients; do not retry chargeable requests blindly. This is a local API without user authentication.
