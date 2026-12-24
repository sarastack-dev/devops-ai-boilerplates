# Colab Notebook to FastAPI + Docker Boilerplate

Convert a Google Colab notebook or standalone Python AI script into a clean, containerized REST API ready for VPS deployment behind Traefik or Nginx.

## Highlights
- **Single-load startup:** Initializes the model once inside FastAPI's `lifespan` handler rather than per request.
- **Optional API key auth:** Leave `API_KEY` empty for local testing, or set it in `.env` to protect `/v1/predict` using constant-time `X-API-Key` validation.
- **Non-root container:** Runs as `appuser` on `python:3.12-slim` with a built-in Python `/health` check (no extra OS packages needed).
- **Loopback-safe by default:** Compose binds to `127.0.0.1:8000` so you can place it behind a reverse proxy with HTTPS before exposing it publicly.

## Quick Start

1. Optional: copy `.env.example` to `.env` and set `API_KEY`.
   ```bash
   cp .env.example .env
   ```

2. Build and start:
   ```bash
   docker compose up -d --build
   ```

3. Test the endpoints:
   ```bash
   curl [http://127.0.0.1:8000/health](http://127.0.0.1:8000/health)

   curl -X POST [http://127.0.0.1:8000/v1/predict](http://127.0.0.1:8000/v1/predict) \
     -H "Content-Type: application/json" \
     -d '{"text": "FastAPI with Docker makes shipping AI models clean."}'
   ```
   If `API_KEY` is set, include `-H "X-API-Key: your_secret_key"`.

4. Interactive docs: open `http://127.0.0.1:8000/docs` in your browser.

## Plugging In Your Colab Code
1. Export your notebook's dependencies into `requirements.txt` (strip Colab-only lines).
2. Load model weights/pipelines inside `ModelService.load()` in `app/main.py`.
3. Move inference code into `ModelService.predict()` and update the Pydantic schemas as needed.
4. For GPU inference (e.g., RunPod / CUDA hosts), switch the base image to a compatible CUDA image and enable GPU access in Compose.
