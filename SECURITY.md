# Security policy

Ziganoryx Studio is currently an alpha, local single-user application. Bind the backend and frontend to loopback only. Do not expose them to public networks or untrusted users.

## Reporting

Use GitHub private vulnerability reporting if enabled, or contact the repository owner privately. Do not publish credentials or exploit details in public issues.

## Security boundaries

- Keep provider API keys in backend process environment variables, never frontend bundles.
- Host and browser Origin validation are defense in depth, not authentication.
- Upload size limits and basic media signatures do not replace full decoding or malware scanning.
- ComfyUI workflows and model weights must come from trusted sources.
- Protect SQLite files and backups with operating-system access controls.
- Disable Uvicorn access logging when prompts may occur in query strings.
- Dependency audits cover core Python requirements and JavaScript dependencies; optional ML dependencies need separate environment-specific audits.

## Release gates

Before a public production release, require passing CI, browser regression tests, dependency audits, authentication and authorization for remote access, and review of model supply chain and resource limits. Live provider and GPU testing remains separate.
