FROM node:22-bookworm-slim AS frontend
WORKDIR /build
COPY frontend/package*.json ./
RUN npm install
COPY frontend/ ./
RUN npm run build

FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 ZIGANORYX_DB=/data/studio.sqlite3
WORKDIR /app
COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt && useradd --create-home --uid 10001 studio && mkdir /data && chown studio:studio /data
COPY backend/ ./
COPY --from=frontend /build/dist /app/web
COPY deploy/container_app.py /app/container_app.py
USER studio
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --start-period=10s CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3)"
CMD ["uvicorn","container_app:app","--host","0.0.0.0","--port","8000","--no-access-log"]
