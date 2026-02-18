# Architektur-Dokumentation

## Systemübersicht

Das Multi-LLM Translation QA System ist eine Multi-Tier-Anwendung mit klarer Trennung zwischen Frontend, Backend und LLM-Services.

## Komponenten

### 1. Frontend (React + TypeScript)

**Verantwortlichkeiten:**
- Benutzeroberfläche für Upload und Konfiguration
- Anzeige der Analyseergebnisse
- Interaktion mit Backend-API

**Hauptkomponenten:**
- `App.tsx`: Haupt-Anwendungskomponente mit State-Management
- `UploadForm.tsx`: Datei-Upload und Modellauswahl
- `ResultsDashboard.tsx`: Ergebnisdarstellung
- `api.ts`: API-Client für Backend-Kommunikation

### 2. Backend (FastAPI + Python)

**Verantwortlichkeiten:**
- RESTful API-Endpunkte
- Dokumentenverarbeitung
- LLM-Orchestrierung
- Ergebnis-Aggregation

**Hauptmodule:**

#### API Layer (`app/api/`)
- `routes.py`: API-Endpunkte und Request-Handling

#### Core Layer (`app/core/`)
- `config.py`: Konfigurationsmanagement

#### Models Layer (`app/models/`)
- `schemas.py`: Pydantic-Modelle für Request/Response

#### Services Layer (`app/services/`)
- `document_processor.py`: PDF/DOCX-Verarbeitung
- `llm_orchestrator.py`: LLM-Koordination
- `result_aggregator.py`: Ergebnisaggregation

### 3. LLM-Integration (Ollama)

**Verantwortlichkeiten:**
- Hosting der LLM-Modelle
- Inferenz-Ausführung
- Modell-Management

## Datenfluss

```
1. User Upload
   ↓
2. Frontend → POST /api/v1/analyze
   ↓
3. Backend empfängt Dateien
   ↓
4. DocumentProcessor extrahiert Text
   ↓
5. LLMOrchestrator erstellt einheitlichen Prompt
   ↓
6. Parallele API-Calls zu Ollama (ein Call pro Modell)
   ↓
7. LLMs analysieren Text und geben JSON zurück
   ↓
8. ResultAggregator fasst Ergebnisse zusammen
   ↓
9. Backend → Response an Frontend
   ↓
10. ResultsDashboard zeigt Ergebnisse an
```

## LLM-Prompt-Design

### System-Prompt (einheitlich für alle Modelle)

```
Du bist ein Prüfer für Übersetzungen.
Vergleiche Originaltext und Übersetzung.
Prüfe Bedeutung, Rechtschreibung und Grammatik.
Ignoriere Stil, Ton oder Lesbarkeit.
```

### User-Prompt-Template

```
Prüfe die folgende Übersetzung auf semantische Korrektheit
sowie Rechtschreib- und Grammatikfehler.

ORIGINALTEXT:
{original_text}

ÜBERSETZUNG:
{translated_text}

Analysiere die Übersetzung und gib deine Antwort
im vorgegebenen JSON-Format zurück.
```

## Response-Schema

Alle LLMs müssen dieses Schema einhalten:

```json
{
  "status": "ok | issue",
  "message": "KEINE FEHLER | Beschreibung",
  "issues": [
    {
      "location": "Absatz X",
      "description": "...",
      "severity": "hoch | mittel"
    }
  ]
}
```

## Parallelisierung

Das System nutzt `asyncio.gather()` für parallele LLM-Calls:

```python
tasks = [call_model(model, prompt) for model in selected_models]
results = await asyncio.gather(*tasks)
```

**Vorteile:**
- Deutlich schnellere Gesamtlaufzeit
- Bessere Ressourcennutzung
- Unabhängige Fehlerbehandlung pro Modell

## Fehlerbehandlung

### Timeout-Strategie
- Default: 120 Sekunden pro LLM-Call
- Bei Timeout: Fehler-ModelResult erstellen
- Keine Blockierung anderer Modelle

### JSON-Parsing-Fehler
- Fallback auf strukturiertes Error-Response
- Logging für Debugging
- System bleibt funktionsfähig

### Dokumentenverarbeitungsfehler
- HTTP 400 mit detaillierter Fehlermeldung
- Validierung vor LLM-Calls
- Unterstützte Formate: PDF, DOCX

## Skalierbarkeit

### Horizontale Skalierung
- Backend ist stateless
- Kann in mehreren Instanzen laufen
- Load Balancer vor Backend

### Vertikale Skalierung
- LLM-Modelle profitieren von mehr RAM/GPU
- Ollama kann auf dedizierter Hardware laufen
- Backend und LLM-Service können getrennt werden

## Sicherheit

### Input-Validierung
- Dateityp-Prüfung
- Dateigrößen-Limit (10MB)
- Modellnamen-Whitelist

### CORS
- Konfigurierbare Origins
- In Production: Nur eigene Domain erlauben

### Rate Limiting
- Kann über Reverse Proxy implementiert werden
- Wichtig bei öffentlichem Deployment

## Monitoring

### Logging
- Strukturiertes Logging im Backend
- Log-Level: INFO für normale Operation
- ERROR für Fehler mit Stack Traces

### Metriken (optional)
- Request-Latency
- LLM-Response-Zeiten
- Fehlerraten pro Modell

## Deployment-Optionen

### 1. Docker Compose (Development/Testing)
```bash
docker-compose up
```

### 2. Kubernetes (Production)
- Separate Deployments für Backend/Frontend
- ConfigMaps für Konfiguration
- Secrets für sensible Daten
- Ingress für Routing

### 3. Bare Metal
- Systemd-Services für Backend
- Nginx für Frontend und Reverse Proxy
- Ollama als System-Service

## Erweiterbarkeit

### Neue LLM-Modelle hinzufügen

1. Modell in Ollama installieren
2. Zu `AVAILABLE_MODELS` in config.py hinzufügen
3. Keine Code-Änderungen nötig

### Neue Dokumentformate unterstützen

1. Parser in `document_processor.py` hinzufügen
2. Zu `ALLOWED_EXTENSIONS` hinzufügen
3. Frontend-Upload anpassen

### Zusätzliche Prüfkriterien

1. System-Prompt erweitern
2. Response-Schema anpassen
3. Frontend-Anzeige erweitern
