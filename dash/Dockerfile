# TEMPLATE: Dockerfile für Streamlit Dashboard
# Anpassen für dein Projekt:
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
# WICHTIG: Root Directory = / (Repository-Root)
# requirements.txt liegt im Repository-Root
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Dashboard-Code kopieren
RUN mkdir -p /app/dash
COPY dash/app.py /app/dash/app.py
COPY dash/start.py /app/dash/start.py

# Verzeichnisse erstellen
RUN mkdir -p /app/artifacts /app/reports

# Streamlit Config
RUN mkdir -p /app/.streamlit
RUN echo "[server]\nport = 8080\naddress = \"0.0.0.0\"\nheadless = true\n[browser]\ngatherUsageStats = false" > /app/.streamlit/config.toml

# Start-Command (nutzt $PORT von Railway)
CMD ["python", "dash/start.py"]

