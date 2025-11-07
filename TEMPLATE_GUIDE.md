# Template-Verwendungsanleitung

**Schritt-für-Schritt Anleitung zur Verwendung dieses Templates**

## 1. Template klonen

```bash
git clone https://github.com/WattWelten/wattweiser-project-template.git
cd wattweiser-project-template
```

## 2. Projekt anpassen

### 2.1 Service-Namen anpassen

**In allen Workflows (`SERVICE_NAME` ersetzen):**

1. `.github/workflows/deploy-railway.yml`
   - `SERVICE_NAME` → z.B. `my-api`
   - `DOCKERFILE_PATH` → z.B. `core-api/Dockerfile`

2. `.github/workflows/deploy-dashboard.yml`
   - `SERVICE_NAME` → z.B. `my-dashboard`
   - `DOCKERFILE_PATH` → z.B. `dash/Dockerfile`

3. `.github/workflows/deploy-service.yml`
   - `SERVICE_NAME` → z.B. `my-service`
   - `DOCKERFILE_PATH` → z.B. `service-template/Dockerfile`

### 2.2 Trigger-Pfade anpassen

**In Workflows `paths` anpassen:**

```yaml
paths:
  - 'core-api/**'  # Anpassen für dein Projekt
  - '.github/workflows/deploy-railway.yml'
```

### 2.3 Environment Variables anpassen

**In Workflows und Code:**

1. **API Service:**
   - `APP_TOKEN` → Dein Token
   - Weitere Variables nach Bedarf

2. **Dashboard Service:**
   - `API_URL` → URL deiner API
   - `API_TOKEN` → Dein Token

3. **Service Template:**
   - Service-spezifische Variables

### 2.4 Code anpassen

1. **API Service (`core-api/src/api/main.py`):**
   - Endpoints hinzufügen
   - Models anpassen
   - Authentication anpassen

2. **Dashboard (`dash/app.py`):**
   - Seiten hinzufügen
   - Visualisierungen anpassen
   - API-Integration anpassen

3. **Service Template (`service-template/`):**
   - Service-Logik implementieren

## 3. Railway-Setup

### 3.1 Railway-Projekt erstellen

1. Railway Dashboard öffnen: https://railway.app
2. "New Project" klicken
3. Projekt-ID notieren (z.B. `8ff3eb98-4f6e-44c3-94d3-b02a15a0db10`)

### 3.2 Services anlegen

**Für jeden Service:**

1. Railway Dashboard → Projekt → "New Service"
2. Service-Name notieren (z.B. `my-api`)
3. **WICHTIG:** Builder auf "Dockerfile" setzen
4. Root Directory auf `/` setzen (oder leer lassen)
5. Dockerfile Path setzen (z.B. `core-api/Dockerfile`)

### 3.3 GitHub Secrets setzen

1. GitHub Repository → Settings → Secrets → Actions
2. "New repository secret" klicken
3. Secrets hinzufügen:
   - `RAILWAY_TOKEN` - Railway Authentication Token
   - `RAILWAY_PROJECT_ID` - Railway Project ID

**Railway Token erstellen:**
- Railway Dashboard → Settings → Tokens → New Token

## 4. Deployment

### 4.1 Erster Deployment

1. **Code committen:**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **GitHub Actions:**
   - Repository → Actions
   - Workflow sollte automatisch starten
   - Status prüfen

3. **Railway prüfen:**
   - Railway Dashboard → Service → Logs
   - Health Check testen

### 4.2 Automatisches Deployment

Nach Setup deployt Railway automatisch bei:
- Push auf `main` Branch
- Änderungen in konfigurierten Pfaden (siehe Workflows)

## 5. Anpassungen

### 5.1 Neue Services hinzufügen

1. **Service-Verzeichnis erstellen:**
   ```bash
   mkdir -p new-service/src
   ```

2. **Dockerfile erstellen:**
   - Basierend auf `service-template/Dockerfile`

3. **Workflow erstellen:**
   - Basierend auf `.github/workflows/deploy-service.yml`
   - Service-Name und Pfade anpassen

4. **Railway Service anlegen:**
   - Railway Dashboard → New Service
   - Konfiguration wie oben

### 5.2 Shared Code verwenden

**Shared Code in `src/`:**

1. Code in `src/` platzieren
2. In Dockerfiles kopieren:
   ```dockerfile
   COPY src/integration /app/src/integration
   ```

3. In Code importieren:
   ```python
   from src.integration.client import IntegrationClient
   ```

### 5.3 Environment Variables

**Railway Variables setzen:**

1. **Via Railway UI:**
   - Service → Variables → Add Variable

2. **Via Railway CLI:**
   ```bash
   railway variables set KEY=value
   ```

3. **Via GitHub Actions:**
   - In Workflows (siehe Templates)

## 6. Troubleshooting

### Problem: Railway findet Dockerfile nicht

**Lösung:**
1. Railway UI → Service → Settings → Build
2. Builder: "Dockerfile" wählen
3. Dockerfile Path: `core-api/Dockerfile` (relativ zum Root)

### Problem: Port-Problem

**Symptom:** "PORT variable must be integer"

**Lösung:**
- **NICHT** PORT-Variable manuell setzen
- Railway setzt PORT automatisch
- Dockerfile/Start-Script verwendet `$PORT` dynamisch

### Problem: Root Directory falsch

**Symptom:** Railway findet Dateien nicht

**Lösung:**
1. Railway UI → Service → Settings → Source
2. Root Directory: LEER oder `/` setzen

### Problem: Shared Code nicht verfügbar

**Symptom:** `src/integration` nicht gefunden

**Lösung:**
- Root Directory muss `/` sein
- Dockerfile muss `src/` kopieren
- Build-Kontext muss Repository-Root sein

## 7. Best Practices

1. **Root Directory:** Immer `/` verwenden
2. **Dockerfile-Pfade:** Relativ zum Root, ohne führenden Slash
3. **Port:** NICHT manuell setzen, Railway setzt automatisch
4. **Environment Variables:** Via Railway UI oder CLI setzen
5. **Git Workflow:** Spezifische Pfade verwenden (`git add core-api/`)

## 8. Weitere Ressourcen

- **Projekt-Template-Guide:** Siehe `docs/PROJECT_TEMPLATE_GUIDE.md` im Osna-Tickets-Projekt
- **Railway-Dokumentation:** https://docs.railway.app
- **GitHub Actions:** https://docs.github.com/en/actions

---

**Letzte Aktualisierung:** 2025-01-11

