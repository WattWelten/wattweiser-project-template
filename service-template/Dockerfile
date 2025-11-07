# TEMPLATE: Dockerfile für generischen Service
# Anpassen für dein Projekt:
# - SERVICE_NAME: Name deines Services
# - requirements.txt Pfad anpassen
# - Code-Pfade anpassen

FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# System deps (optional)
RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl && rm -rf /var/lib/apt/lists/*

# Dependencies installieren
# WICHTIG: Root Directory = / (Repository-Root)
COPY service-template/requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Service-Code kopieren
COPY service-template/src/ src/
COPY service-template/start.py start.py

# Port setzen (Railway setzt $PORT automatisch)
# Fallback: 8080 für lokale Tests
ENV PORT=8080

# Start-Command
CMD ["python", "start.py"]

