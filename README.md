# WattWeiser Project Template

**Wiederverwendbare Projektstruktur für Multi-Service-Anwendungen mit Railway-Deployment**

Dieses Template basiert auf den Learnings aus dem Osna-Tickets-Projekt und bietet eine vollständige Basisstruktur für neue Projekte.

## 🚀 Quick Start

1. **Template klonen:**
   ```bash
   git clone https://github.com/WattWelten/wattweiser-project-template.git
   cd wattweiser-project-template
   ```

2. **Anpassen für dein Projekt:**
   - Service-Namen in Workflows anpassen
   - Dockerfile-Pfade prüfen
   - Environment Variables konfigurieren
   - Code anpassen

3. **Railway-Setup:**
   - Railway-Projekt erstellen
   - Services anlegen
   - GitHub Secrets setzen (`RAILWAY_TOKEN`, `RAILWAY_PROJECT_ID`)

4. **Deployen:**
   - Push auf `main` Branch
   - GitHub Actions deployt automatisch

## 📁 Projektstruktur

```
projekt-name/
├── .github/workflows/      # GitHub Actions Workflows
│   ├── deploy-railway.yml  # API-Deployment
│   ├── deploy-dashboard.yml # Dashboard-Deployment
│   └── deploy-service.yml  # Generisches Service-Deployment
├── core-api/               # FastAPI Backend Service
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── src/api/
│   │   └── main.py
│   └── start.py
├── dash/                   # Streamlit Dashboard
│   ├── Dockerfile
│   ├── app.py
│   └── start.py
├── service-template/       # Generisches Service-Template
│   ├── Dockerfile
│   ├── requirements.txt
│   └── src/
├── src/                    # Shared Python Code
│   └── integration/
├── docs/                   # Dokumentation
├── .gitignore
├── railway.toml
└── README.md
```

## 🔧 Services

### API Service (`core-api/`)

FastAPI Backend Service mit:
- REST-API Endpoints
- Authentication (Bearer Token)
- Health Check
- Shared Code Integration

**Deployment:**
- Workflow: `.github/workflows/deploy-railway.yml`
- Service-Name: `SERVICE_NAME` (anpassen)
- Dockerfile: `core-api/Dockerfile`

### Dashboard Service (`dash/`)

Streamlit Dashboard mit:
- Interaktive Visualisierungen
- API-Integration
- Multi-Page Navigation

**Deployment:**
- Workflow: `.github/workflows/deploy-dashboard.yml`
- Service-Name: `SERVICE_NAME` (anpassen)
- Dockerfile: `dash/Dockerfile`

### Service Template (`service-template/`)

Generisches Service-Template für:
- Integration Services
- Background Workers
- Custom Services

**Deployment:**
- Workflow: `.github/workflows/deploy-service.yml`
- Service-Name: `SERVICE_NAME` (anpassen)
- Dockerfile: `service-template/Dockerfile`

## 🚂 Railway Deployment

### Voraussetzungen

1. **Railway Account:** https://railway.app
2. **GitHub Secrets:**
   - `RAILWAY_TOKEN` - Railway Authentication Token
   - `RAILWAY_PROJECT_ID` - Railway Project ID

### Setup

1. **Railway-Projekt erstellen:**
   - Railway Dashboard → New Project
   - Projekt-ID notieren

2. **Services anlegen:**
   - Railway Dashboard → New Service
   - Service-Namen notieren

3. **GitHub Secrets setzen:**
   - GitHub Repository → Settings → Secrets → Actions
   - `RAILWAY_TOKEN` hinzufügen
   - `RAILWAY_PROJECT_ID` hinzufügen

4. **Workflows anpassen:**
   - `SERVICE_NAME` durch echten Service-Namen ersetzen
   - `DOCKERFILE_PATH` prüfen
   - Trigger-Pfade anpassen

### Wichtige Konfigurationen

**Root Directory:** Immer `/` (Repository-Root)
- Railway UI → Service → Settings → Source → Root Directory: LEER oder `/`

**Dockerfile Path:** Relativ zum Root, ohne führenden Slash
- Beispiel: `core-api/Dockerfile` (nicht `/core-api/Dockerfile`)

**Builder:** Immer "Dockerfile" wählen
- Railway UI → Service → Settings → Build → Builder: "Dockerfile"

**Port:** NICHT manuell setzen
- Railway setzt `$PORT` automatisch
- Dockerfile/Start-Script verwendet `$PORT` dynamisch

## 📚 Dokumentation

- **TEMPLATE_GUIDE.md** - Detaillierte Anleitung zur Template-Verwendung
- **docs/SETUP.md** - Setup-Anleitung
- **docs/DEPLOYMENT.md** - Deployment-Guide
- **docs/ARCHITECTURE.md** - Architektur-Übersicht

## 🔍 Troubleshooting

### Railway findet Dockerfile nicht

**Lösung:**
1. Railway UI → Service → Settings → Build
2. Builder: "Dockerfile" wählen
3. Dockerfile Path: `core-api/Dockerfile` (relativ zum Root)

### Port-Problem

**Symptom:** "PORT variable must be integer"

**Lösung:**
- **NICHT** PORT-Variable manuell setzen
- Railway setzt PORT automatisch
- Dockerfile/Start-Script verwendet `$PORT` dynamisch

### Root Directory falsch

**Symptom:** Railway findet Dateien nicht

**Lösung:**
1. Railway UI → Service → Settings → Source
2. Root Directory: LEER oder `/` setzen

## 📖 Weitere Ressourcen

- **Projekt-Template-Guide:** Siehe `docs/PROJECT_TEMPLATE_GUIDE.md` im Osna-Tickets-Projekt
- **Railway-Dokumentation:** https://docs.railway.app
- **GitHub Actions:** https://docs.github.com/en/actions

## 📝 Anpassen für dein Projekt

1. **Service-Namen:** In allen Workflows `SERVICE_NAME` ersetzen
2. **Dockerfile-Pfade:** Prüfen und anpassen
3. **Environment Variables:** In Workflows und Code anpassen
4. **Code:** Service-spezifische Logik implementieren
5. **Dokumentation:** README.md und docs/ anpassen

## 🤝 Kontakt

**WattWeiser**  
www.wattweiser.com  
Team: Henning (CEO/CTO)

---

**Letzte Aktualisierung:** 2025-01-11

