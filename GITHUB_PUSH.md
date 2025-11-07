# GitHub Repository erstellen und pushen

**Anleitung zum Erstellen eines GitHub-Repositories und Push des Templates**

## 1. GitHub Repository erstellen

1. GitHub öffnen: https://github.com
2. "New Repository" klicken
3. Repository-Name eingeben: z.B. `wattweiser-project-template`
4. Beschreibung: "Wiederverwendbare Projektstruktur für Multi-Service-Anwendungen mit Railway-Deployment"
5. **WICHTIG:** Repository als **Public** oder **Private** erstellen (je nach Bedarf)
6. **NICHT** "Initialize with README" aktivieren (Repository ist bereits initialisiert)
7. "Create repository" klicken

## 2. Remote hinzufügen und pushen

**Option A: Repository-Name ist `wattweiser-project-template`**

```bash
cd D:\Wattweiser_Project_Template
git remote add origin https://github.com/WattWelten/wattweiser-project-template.git
git branch -M main
git push -u origin main
```

**Option B: Anderer Repository-Name**

```bash
cd D:\Wattweiser_Project_Template
git remote add origin https://github.com/WattWelten/DEIN-REPO-NAME.git
git branch -M main
git push -u origin main
```

## 3. Authentifizierung

**Falls Authentifizierung erforderlich:**

1. **Personal Access Token erstellen:**
   - GitHub → Settings → Developer settings → Personal access tokens → Tokens (classic)
   - "Generate new token" klicken
   - Scopes: `repo` aktivieren
   - Token generieren und kopieren

2. **Bei Push verwenden:**
   - Username: Dein GitHub-Username
   - Password: Personal Access Token (nicht dein Passwort!)

**Oder SSH verwenden:**

```bash
git remote set-url origin git@github.com:WattWelten/wattweiser-project-template.git
git push -u origin main
```

## 4. Prüfen

Nach erfolgreichem Push:

1. GitHub Repository öffnen
2. Alle Dateien sollten sichtbar sein
3. README.md sollte angezeigt werden

## 5. Template verwenden

**Andere können das Template jetzt verwenden:**

```bash
git clone https://github.com/WattWelten/wattweiser-project-template.git
cd wattweiser-project-template
```

---

**Letzte Aktualisierung:** 2025-01-11

