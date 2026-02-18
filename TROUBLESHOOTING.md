# Troubleshooting Guide

## Häufige Probleme und Lösungen

### Problem: "Fehler beim Laden der verfügbaren Modelle" im Frontend

**Symptom:**
- Frontend zeigt Fehlermeldung beim Start
- Keine Modelle werden angezeigt

**Ursache:**
- Frontend kann nicht mit Backend kommunizieren
- CORS-Problem oder falsche API-URL

**Lösung:**

1. **Prüfe, ob Backend läuft:**
```bash
curl http://localhost:8000/api/v1/health
# Sollte zeigen: {"status":"healthy","service":"Multi-LLM Translation QA"}
```

2. **Prüfe, ob API über Proxy erreichbar ist:**
```bash
curl http://localhost/api/v1/models
# Sollte Modelle zurückgeben
```

3. **Wenn API nicht erreichbar, prüfe Container:**
```bash
docker-compose ps
# Beide Container sollten "Up" sein
```

4. **Prüfe Logs:**
```bash
docker-compose logs backend
docker-compose logs frontend
```

5. **Neustart aller Services:**
```bash
docker-compose down
docker-compose up -d
```

6. **Browser-Cache leeren:**
- Strg+Shift+R (Windows/Linux)
- Cmd+Shift+R (macOS)

---

### Problem: Ollama-Verbindungsfehler

**Symptom:**
```
Failed to connect to Ollama at http://host.docker.internal:11434
```

**Lösung:**

1. **Prüfe, ob Ollama läuft:**
```bash
ollama list
```

2. **Starte Ollama, falls nicht laufend:**
```bash
ollama serve
```

3. **Prüfe Ollama-API:**
```bash
curl http://localhost:11434/api/tags
```

4. **Bei macOS/Linux: Docker Desktop Einstellungen:**
- Docker Desktop → Settings → Resources → Network
- Stelle sicher, dass "host.docker.internal" funktioniert

---

### Problem: Modelle nicht verfügbar

**Symptom:**
- Frontend zeigt leere Modell-Liste
- Oder: "Model not found" Fehler

**Lösung:**

1. **Prüfe installierte Modelle:**
```bash
ollama list
```

2. **Installiere fehlende Modelle:**
```bash
ollama pull llama3.2:3b
ollama pull phi3:mini
ollama pull gemma2:2b
ollama pull qwen2.5:3b
```

3. **Prüfe Backend-Konfiguration:**
```bash
# In backend/app/core/config.py sollten die Modelle definiert sein
cat backend/app/core/config.py | grep AVAILABLE_MODELS
```

4. **Backend neustarten:**
```bash
docker-compose restart backend
```

---

### Problem: "Out of Memory" während Analyse

**Symptom:**
- Analyse bricht ab
- Docker-Container crasht
- System wird sehr langsam

**Lösung:**

1. **Weniger Modelle verwenden:**
- Wähle nur 1-2 Modelle im Frontend

2. **Kleinere Dokumente testen:**
- Erst mit 1-2 Seiten testen
- Dann schrittweise größere Dokumente

3. **Docker RAM erhöhen:**
```bash
# Docker Desktop → Settings → Resources → Memory
# Erhöhe auf mindestens 8 GB
```

4. **Kleinere Modelle verwenden:**
- Nutze nur 2B-3B Modelle
- Entferne große Modelle (8B+)

---

### Problem: Analyse dauert sehr lange

**Symptom:**
- Analyse hängt bei "Analyse läuft..."
- Keine Antwort nach 5+ Minuten

**Lösung:**

1. **Prüfe Backend-Logs:**
```bash
docker-compose logs -f backend
# Sollte LLM-Aufrufe zeigen
```

2. **Timeout erhöhen (falls nötig):**
```python
# In backend/app/core/config.py
LLM_TIMEOUT: int = 240  # Erhöhe auf 4 Minuten
```

3. **Prüfe Ollama-Performance:**
```bash
# Direkter Test
curl -X POST http://localhost:11434/api/generate \
  -d '{"model": "llama3.2:3b", "prompt": "Hello", "stream": false}'
```

4. **CPU/GPU-Auslastung prüfen:**
```bash
# macOS
top
# Oder Activity Monitor

# Linux
htop
```

---

### Problem: Docker Build schlägt fehl

**Symptom:**
```
ERROR: failed to solve: executor failed running
```

**Lösung:**

1. **Prüfe Docker Disk Space:**
```bash
docker system df
```

2. **Bereinige Docker:**
```bash
docker system prune -a
```

3. **Rebuild ohne Cache:**
```bash
docker-compose build --no-cache
```

4. **Einzelne Services bauen:**
```bash
docker-compose build backend
docker-compose build frontend
```

---

### Problem: Port bereits belegt

**Symptom:**
```
Error: port 8000 is already allocated
```

**Lösung:**

1. **Finde Prozess auf Port:**
```bash
# macOS/Linux
lsof -i :8000
lsof -i :80

# Windows
netstat -ano | findstr :8000
```

2. **Stoppe anderen Prozess:**
```bash
# Oder ändere Ports in docker-compose.yml
```

3. **Alternative Ports verwenden:**
```yaml
# In docker-compose.yml
services:
  backend:
    ports:
      - "8001:8000"  # Ändere von 8000 auf 8001
  frontend:
    ports:
      - "8080:80"    # Ändere von 80 auf 8080
```

---

### Problem: CORS-Fehler im Browser

**Symptom:**
```
Access to XMLHttpRequest has been blocked by CORS policy
```

**Lösung:**

1. **Prüfe Backend CORS-Konfiguration:**
```python
# backend/app/core/config.py
BACKEND_CORS_ORIGINS: List[str] = [
    "http://localhost:3000",
    "http://localhost:5173",
    "http://localhost"  # Wichtig für Production
]
```

2. **Backend neustarten:**
```bash
docker-compose restart backend
```

3. **Nutze Nginx-Proxy:**
- API sollte über `/api` statt direkten Port erreichbar sein

---

### Problem: Frontend zeigt weiße Seite

**Symptom:**
- Nur weiße Seite, keine Inhalte
- Keine Fehlermeldung

**Lösung:**

1. **Browser-Console öffnen:**
- F12 oder Rechtsklick → "Untersuchen"
- Prüfe Console auf JavaScript-Fehler

2. **Frontend neu bauen:**
```bash
docker-compose build frontend
docker-compose up -d frontend
```

3. **Browser-Cache leeren:**
- Strg+Shift+Delete
- Alle Browserdaten löschen

4. **Inkognito-Modus testen:**
- Neues privates Fenster öffnen
- http://localhost aufrufen

---

## Debugging-Befehle

### Container-Status prüfen
```bash
docker-compose ps
docker-compose logs backend
docker-compose logs frontend
docker-compose logs -f  # Follow logs
```

### API testen
```bash
# Health Check
curl http://localhost:8000/api/v1/health

# Modelle abrufen
curl http://localhost:8000/api/v1/models

# Über Proxy
curl http://localhost/api/v1/models
```

### Container neustarten
```bash
# Einzelner Service
docker-compose restart backend

# Alle Services
docker-compose restart

# Vollständiger Neustart
docker-compose down
docker-compose up -d
```

### In Container einloggen
```bash
# Backend
docker-compose exec backend bash

# Frontend
docker-compose exec frontend sh
```

### Netzwerk prüfen
```bash
# Docker-Netzwerk anzeigen
docker network ls

# Details zu app-network
docker network inspect multi-agent-system_app-network
```

---

## Logs sammeln für Bug-Report

Wenn du einen Bug melden möchtest:

```bash
# Alle relevanten Informationen sammeln
echo "=== Docker Version ===" > debug.log
docker --version >> debug.log

echo "\n=== Container Status ===" >> debug.log
docker-compose ps >> debug.log

echo "\n=== Backend Logs ===" >> debug.log
docker-compose logs backend >> debug.log

echo "\n=== Frontend Logs ===" >> debug.log
docker-compose logs frontend >> debug.log

echo "\n=== Ollama Status ===" >> debug.log
ollama list >> debug.log

# Datei debug.log enthält nun alle Infos
```

---

## Hilfreiche Ressourcen

- **Logs in Echtzeit:** `docker-compose logs -f`
- **Container Shell:** `docker-compose exec backend bash`
- **API Docs:** http://localhost:8000/docs
- **Swagger UI:** http://localhost:8000/redoc

---

## Performance-Optimierung

### Für schnellere Analyse:

1. **Nutze nur 1-2 kleine Modelle:**
```bash
# Nur diese installieren:
ollama pull llama3.2:3b
ollama pull phi3:mini
```

2. **Reduziere Timeout:**
```python
# backend/app/core/config.py
LLM_TIMEOUT: int = 60  # Statt 120
```

3. **Kleinere Test-Dokumente:**
- Maximal 1-2 Seiten für Tests

---

## Kompletter Reset

Wenn nichts funktioniert:

```bash
# 1. Alles stoppen
docker-compose down

# 2. Docker aufräumen
docker system prune -a --volumes

# 3. Neu bauen
docker-compose build --no-cache

# 4. Starten
docker-compose up -d

# 5. Logs prüfen
docker-compose logs -f
```

---

## Support

Bei weiteren Problemen:
1. Prüfe GitHub Issues
2. Erstelle neues Issue mit debug.log
3. Beschreibe das Problem genau
