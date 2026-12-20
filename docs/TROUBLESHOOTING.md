# Troubleshooting

| Symptom | Check |
|---|---|
| Studio does not open | Check docker compose ps and docker compose logs studio, or native launcher logs. |
| Port occupied | Stop the conflicting process or use the documented default ports after resolving the conflict. |
| Cloud provider unavailable | Check private environment configuration, account access and provider response. Never paste API keys into issues. |
| Local AI unavailable | Check native Ollama and ComfyUI loopback services. Compose does not reach host loopback services. |
| CUDA unavailable | Run nvidia-smi and the GPU diagnostics script in the relevant inference environment. |
| GPU out of memory | Reduce model size, resolution or concurrent workloads; inspect free VRAM. |
| Video fails | Verify trusted workflow JSON, node IDs, checkpoints and required custom nodes. |
| Desktop fails to launch | Start Compose first and verify /api/health. |
| Asset save fails | Download the output manually and inspect storage capacity and upload limits. |

Report reproducible steps, OS, version, sanitized logs and request ID where available. Do not share private media, secrets or databases. Back up data before recovery operations.
