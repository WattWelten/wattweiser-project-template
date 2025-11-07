# Architektur-Übersicht

**System-Architektur des Template-Projekts**

## Übersicht

Das Template-Projekt besteht aus mehreren Services, die unabhängig deployed werden können:

1. **API Service** - FastAPI Backend
2. **Dashboard Service** - Streamlit Frontend
3. **Service Template** - Generisches Service-Template

## Architektur-Diagramm

```
┌─────────────────────────────────────────────────────────────┐
│                    GitHub Repository                          │
│  - Code                                                      │
│  - GitHub Actions Workflows                                  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              GitHub Actions (CI/CD)                          │
│  - deploy-railway.yml (API)                                  │
│  - deploy-dashboard.yml (Dashboard)                         │
│  - deploy-service.yml (Service)                              │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│                    Railway Platform                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  API Service │  │  Dashboard   │  │   Service    │     │
│  │  (FastAPI)   │  │  (Streamlit) │  │  (Template)  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

## Services

### API Service (`core-api/`)

**Technologie:**
- FastAPI 0.115.4+
- Uvicorn (ASGI Server)
- Python 3.11+

**Funktionen:**
- REST-API Endpoints
- Authentication (Bearer Token)
- Health Check
- Shared Code Integration

**Deployment:**
- Workflow: `.github/workflows/deploy-railway.yml`
- Dockerfile: `core-api/Dockerfile`
- Port: Dynamisch (`$PORT`)

### Dashboard Service (`dash/`)

**Technologie:**
- Streamlit 1.24.0+
- Plotly (Visualisierungen)
- Python 3.11+

**Funktionen:**
- Interaktive Visualisierungen
- API-Integration
- Multi-Page Navigation

**Deployment:**
- Workflow: `.github/workflows/deploy-dashboard.yml`
- Dockerfile: `dash/Dockerfile`
- Port: Dynamisch (`$PORT`)

### Service Template (`service-template/`)

**Technologie:**
- Python 3.11+
- Anpassbar für verschiedene Use Cases

**Funktionen:**
- Integration Services
- Background Workers
- Custom Services

**Deployment:**
- Workflow: `.github/workflows/deploy-service.yml`
- Dockerfile: `service-template/Dockerfile`
- Port: Dynamisch (`$PORT`)

## Shared Code

### Struktur

```
src/
├── __init__.py
└── integration/
    ├── __init__.py
    └── client.py
```

### Verwendung

**In Services:**
```python
from src.integration.client import IntegrationClient
```

**In Dockerfiles:**
```dockerfile
COPY src/integration /app/src/integration
```

## Datenfluss

### API → Dashboard

1. Dashboard lädt Daten von API
2. API stellt REST-Endpoints bereit
3. Authentication via Bearer Token

### Service-Kommunikation

- Services können unabhängig deployed werden
- Kommunikation via HTTP/REST
- Environment Variables für URLs

## Deployment-Architektur

### Railway-Konfiguration

**Einheitliche Konfiguration:**
- Root Directory: `/` (Repository-Root)
- Builder: Dockerfile
- Port: Dynamisch (`$PORT`)

### GitHub Actions

**Workflow-Pattern:**
1. Checkout Code
2. Setup Railway CLI
3. Link Project
4. Set Variables
5. Deploy Service
6. Wait for Deployment
7. Check Status

## Best Practices

1. **Service-Isolation:** Jeder Service ist unabhängig
2. **Shared Code:** Gemeinsamer Code in `src/`
3. **Environment Variables:** Service-spezifische Konfiguration
4. **Monitoring:** Health Checks für alle Services
5. **Error-Handling:** Graceful Degradation

---

**Letzte Aktualisierung:** 2025-01-11

