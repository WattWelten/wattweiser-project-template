# Setup-Anleitung

**Schritt-für-Schritt Anleitung zum Setup eines neuen Projekts**

## Voraussetzungen

- Python 3.11+
- Git
- Railway Account
- GitHub Account

## 1. Lokales Setup

### 1.1 Repository klonen

```bash
git clone https://github.com/WattWelten/wattweiser-project-template.git
cd wattweiser-project-template
```

### 1.2 Virtual Environment erstellen

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1  # Windows PowerShell
source .venv/bin/activate     # Linux/Mac
```

### 1.3 Dependencies installieren

```bash
pip install -U pip
pip install -r requirements.txt
pip install -r core-api/requirements.txt
```

### 1.4 Lokal testen

**API Service:**
```bash
cd core-api
python start.py
# API läuft auf http://localhost:8080
```

**Dashboard:**
```bash
streamlit run dash/app.py
# Dashboard läuft auf http://localhost:8501
```

## 2. Railway-Setup

### 2.1 Railway Account erstellen

1. Railway Dashboard öffnen: https://railway.app
2. Account erstellen (GitHub-Login möglich)

### 2.2 Railway CLI installieren

```bash
npm i -g @railway/cli
railway login
```

### 2.3 Projekt erstellen

1. Railway Dashboard → "New Project"
2. Projekt-ID notieren

### 2.4 Services anlegen

**Für jeden Service:**

1. Railway Dashboard → Projekt → "New Service"
2. Service-Name notieren
3. **WICHTIG:** Builder auf "Dockerfile" setzen
4. Root Directory auf `/` setzen
5. Dockerfile Path setzen

## 3. GitHub-Setup

### 3.1 Repository erstellen

1. GitHub → "New Repository"
2. Repository-Name wählen
3. Repository erstellen

### 3.2 GitHub Secrets setzen

1. Repository → Settings → Secrets → Actions
2. Secrets hinzufügen:
   - `RAILWAY_TOKEN` - Railway Authentication Token
   - `RAILWAY_PROJECT_ID` - Railway Project ID

**Railway Token erstellen:**
- Railway Dashboard → Settings → Tokens → New Token

### 3.3 Workflows anpassen

1. `.github/workflows/deploy-railway.yml`
   - `SERVICE_NAME` ersetzen
   - `DOCKERFILE_PATH` prüfen

2. `.github/workflows/deploy-dashboard.yml`
   - `SERVICE_NAME` ersetzen
   - `DOCKERFILE_PATH` prüfen

3. `.github/workflows/deploy-service.yml`
   - `SERVICE_NAME` ersetzen
   - `DOCKERFILE_PATH` prüfen

## 4. Deployment

### 4.1 Code pushen

```bash
git add .
git commit -m "Initial commit"
git push origin main
```

### 4.2 Deployment prüfen

1. **GitHub Actions:**
   - Repository → Actions
   - Workflow-Status prüfen

2. **Railway:**
   - Railway Dashboard → Service → Logs
   - Health Check testen

## 5. Nach dem Setup

### 5.1 Environment Variables setzen

**Via Railway UI:**
- Service → Variables → Add Variable

**Via Railway CLI:**
```bash
railway variables set KEY=value
```

### 5.2 Custom Domains (optional)

1. Railway Dashboard → Service → Settings → Domains
2. Custom Domain hinzufügen
3. DNS-Einträge konfigurieren

### 5.3 Monitoring

- Railway Dashboard → Service → Metrics
- Logs prüfen
- Health Checks testen

---

**Letzte Aktualisierung:** 2025-01-11

