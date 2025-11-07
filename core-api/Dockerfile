# TEMPLATE: Dockerfile für FastAPI Backend Service
# Anpassen für dein Projekt:
# - SERVICE_NAME: Name deines Services
# - requirements.txt Pfad anpassen
# - Code-Pfade anpassen

FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl && rm -rf /var/lib/apt/lists/*

# Dependencies installieren
# WICHTIG: Root Directory = / (Repository-Root), Build-Kontext = Repository-Root
# core-api/requirements.txt ist verfügbar im Repository-Root
COPY core-api/requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# API-Code kopieren
COPY core-api/src/api /app/src/api

# Shared Code kopieren (WICHTIG!)
# src/integration liegt im Repository-Root
# Nur kopieren wenn vorhanden
COPY src/integration /app/src/integration 2>/dev/null || echo "src/integration nicht vorhanden, überspringe"

# src/__init__.py sicherstellen (damit src als Python-Paket erkannt wird)
RUN echo "# src package" > /app/src/__init__.py

# Verzeichnisse erstellen
RUN mkdir -p /app/artifacts

# Artefakte kopieren (optional - nur wenn vorhanden)
# COPY artifacts/quick_wins.csv /app/artifacts/quick_wins.csv

# Port setzen (Railway setzt $PORT automatisch)
# Fallback: 8080 für lokale Tests
ENV PORT=8080

# Start-Command
CMD uvicorn src.api.main:app --host 0.0.0.0 --port $PORT

