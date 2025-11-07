# Deployment-Guide

**Vollständige Anleitung zum Deployment auf Railway**

## Übersicht

Dieses Template unterstützt automatisches Deployment auf Railway via GitHub Actions.

## Deployment-Architektur

```
GitHub Repository
    ↓ (Push auf main)
GitHub Actions Workflow
    ↓ (Railway CLI)
Railway Platform
    ↓ (Docker Build)
Railway Service
```

## Voraussetzungen

1. **Railway Account:** https://railway.app
2. **GitHub Secrets:**
   - `RAILWAY_TOKEN` - Railway Authentication Token
   - `RAILWAY_PROJECT_ID` - Railway Project ID

## Railway-Konfiguration

### Root Directory

**WICHTIG:** Immer `/` (Repository-Root) verwenden

**Grund:**
- Shared Code in `src/` muss verfügbar sein
- `requirements.txt` liegt im Repository-Root
- Einheitliche Konfiguration für alle Services

**Railway UI:**
- Service → Settings → Source → Root Directory: LEER oder `/`

### Dockerfile Path

**WICHTIG:** Relativ zum Root, ohne führenden Slash

**Richtig:**
- `core-api/Dockerfile`
- `dash/Dockerfile`

**Falsch:**
- `/core-api/Dockerfile` (wird als absoluter Pfad interpretiert)

**Railway UI:**
- Service → Settings → Build → Dockerfile Path: `core-api/Dockerfile`

### Builder

**WICHTIG:** Immer "Dockerfile" wählen

**Railway UI:**
- Service → Settings → Build → Builder: "Dockerfile"

### Port

**WICHTIG:** NICHT manuell setzen

- Railway setzt `$PORT` automatisch
- Dockerfile/Start-Script verwendet `$PORT` dynamisch

## GitHub Actions Workflows

### Workflow-Struktur

1. **Checkout Code**
2. **Setup Railway CLI**
3. **Link Project and Deploy**
4. **Set Environment Variables**
5. **Redeploy with Variables**
6. **Wait for Deployment**
7. **Check Deployment Status**

### Workflow-Anpassungen

**Für jedes Projekt:**

1. `SERVICE_NAME` ersetzen
2. `DOCKERFILE_PATH` prüfen
3. Trigger-Pfade anpassen
4. Environment Variables anpassen

## Environment Variables

### Railway Variables

**Wichtige Variables:**
- `RAILWAY_SERVICE_ROOT=/` - Root Directory
- `RAILWAY_DOCKERFILE_PATH=core-api/Dockerfile` - Dockerfile Path
- `RAILWAY_SERVICE_NAME=service-name` - Service Name

**Setzen via CLI:**
```bash
railway variables set KEY=value
railway variables set KEY=value --skip-deploys
```

**Setzen via GitHub Actions:**
```yaml
railway variables --project $RAILWAY_PROJECT_ID --service SERVICE_NAME \
  --set "KEY=value" --skip-deploys
```

### Application Variables

**API Service:**
- `APP_TOKEN` - Bearer Token für API-Authentifizierung

**Dashboard Service:**
- `API_URL` - URL der API
- `API_TOKEN` - Bearer Token für API-Authentifizierung
- `USE_API` - API-Integration aktivieren

## Deployment-Prozess

### 1. Code pushen

```bash
git add .
git commit -m "Deploy changes"
git push origin main
```

### 2. GitHub Actions

- Workflow startet automatisch
- Railway CLI authentifiziert sich
- Projekt wird verlinkt
- Service wird deployed

### 3. Railway Build

- Dockerfile wird gebaut
- Dependencies werden installiert
- Code wird kopiert
- Service wird gestartet

### 4. Health Check

- `/health` Endpoint wird getestet
- Logs werden geprüft
- Deployment-Status wird angezeigt

## Troubleshooting

### Deployment schlägt fehl

**Prüfen:**
1. GitHub Actions Logs
2. Railway Service Logs
3. Environment Variables
4. Dockerfile-Pfad
5. Root Directory

### Service startet nicht

**Prüfen:**
1. Railway Logs
2. Health Check
3. Port-Konfiguration
4. Dependencies

### Environment Variables nicht angewendet

**Lösung:**
- `--skip-deploys` Flag beachten
- Nach Variable-Setup `sleep 10` einfügen
- Redeploy nach Variable-Setup

## Best Practices

1. **Root Directory:** Immer `/` verwenden
2. **Dockerfile-Pfade:** Relativ zum Root, ohne führenden Slash
3. **Port:** NICHT manuell setzen
4. **Environment Variables:** Via Railway UI oder CLI setzen
5. **Monitoring:** Logs und Metrics regelmäßig prüfen

---

**Letzte Aktualisierung:** 2025-01-11

