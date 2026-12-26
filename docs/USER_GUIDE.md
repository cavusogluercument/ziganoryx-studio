# User guide

## Start the studio
Install Docker with Compose, clone the repository, and run `docker compose up --build -d --wait`. Open http://127.0.0.1:8000. For native Windows and local AI use the root PowerShell launcher with Python 3.12 and Node 22 installed.

## Workspaces
- Dashboard: create projects, inspect history and analytics.
- Image: enter a prompt, choose a supported engine and size, generate and download.
- Motion: configure a trusted ComfyUI video workflow before submitting jobs; preview and download completed videos.
- Canvas: import an image, adjust and export. Optional AI operations require separately configured dependencies or cloud credentials.
- Voice: preview browser speech or generate cloud MP3.
- Creator: prepare editorial briefs and review AI drafts before publishing.
- Media Library: manage saved assets; download important outputs before deleting.
- Local AI: inspect service availability and installed models.
- Settings: change theme and inspect provider configuration.

Cloud generation may incur charges and sends relevant inputs to the provider. Local AI requires separately installed models. A configured provider is not proof of successful inference.

## Data and shutdown
Compose stores data in a named volume. Use `docker compose down` to stop without deleting it. Never use `down -v` unless intentional. See README backup instructions. Keep the service on loopback.
