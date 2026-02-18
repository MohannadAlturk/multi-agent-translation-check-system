# Multi-LLM Translation Quality Assurance System

Ein intelligentes Qualitätssicherungssystem für Übersetzungen, das mehrere LLM-Modelle parallel einsetzt, um semantische Korrektheit sowie Rechtschreib- und Grammatikfehler zu prüfen.

## Übersicht

Dieses System dient der qualitativen Überprüfung von Übersetzungen auf Bedeutungsebene und Rechtschreibung/Grammatik. Es verwendet mehrere lokal laufende LLMs über Ollama, um konsistente und vergleichbare Prüfergebnisse zu liefern.

### Hauptfunktionen

- **Multi-LLM-Analyse**: Parallele Prüfung durch mehrere KI-Modelle
- **Semantische Prüfung**: Erkennung von Bedeutungsfehlern
- **Grammatikprüfung**: Rechtschreib- und Grammatikfehler-Erkennung
- **Dokumentenunterstützung**: PDF und DOCX
- **Transparente Ergebnisse**: Detaillierte Übersicht pro Modell
- **Web-Interface**: Benutzerfreundliche React-Oberfläche

## Architektur

```
Frontend (React + TypeScript)
    ↓
Backend API (FastAPI + Python)
    ↓
Dokumentenverarbeitung (PDF/DOCX)
    ↓
Text-Alignment
    ↓
Parallelisierte LLM-Agenten (Ollama)
    ↓
Ergebnis-Aggregator
    ↓
Dashboard-Anzeige
```

## Technologie-Stack

### Backend
- **Python 3.11+**
- **FastAPI**: Moderne, schnelle Web-API
- **Ollama**: Lokale LLM-Runtime
- **PyPDF2**: PDF-Verarbeitung
- **python-docx**: DOCX-Verarbeitung

### Frontend
- **React 18**: UI-Framework
- **TypeScript**: Typsicheres JavaScript
- **Vite**: Build-Tool
- **Axios**: HTTP-Client

### LLM-Modelle

**Standard (Laptop-freundlich):**
- Llama 3.2 (3B) - Schnell & effizient
- Phi-3 Mini (3.8B) - Exzellentes Reasoning
- Gemma 2 (2B) - Sehr schnell
- Qwen 2.5 (3B) - Gute Mehrsprachigkeit

**Optional (für leistungsstarke Hardware):**
- Qwen 2.5 (14B Instruct)
- Llama 3.1 (8B Instruct)
- Mixtral 8x7B

> 💡 **Tipp**: Siehe [LAPTOP_SETUP.md](LAPTOP_SETUP.md) für Details zu kleinen Modellen

## Voraussetzungen

1. **Docker & Docker Compose** (empfohlen)
2. **Ollama** installiert und laufend
3. Die gewünschten LLM-Modelle in Ollama heruntergeladen

### Ollama installieren

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows: Download von https://ollama.ai
```

### LLM-Modelle herunterladen

**Für Laptop-Tests (empfohlen):**
```bash
ollama pull llama3.2:3b      # ~2 GB
ollama pull phi3:mini         # ~2.3 GB
ollama pull gemma2:2b         # ~1.6 GB
ollama pull qwen2.5:3b        # ~1.9 GB
```

**Für leistungsstarke Systeme:**
```bash
ollama pull qwen2.5:14b-instruct  # ~8 GB
ollama pull llama3.1:8b-instruct  # ~5 GB
ollama pull mixtral:8x7b          # ~26 GB
```

> 📖 **Siehe auch**: [LAPTOP_SETUP.md](LAPTOP_SETUP.md) für ausführliche Anleitung zu kleinen Modellen

## Installation & Start

### Mit Docker Compose (empfohlen)

1. Repository klonen und in das Verzeichnis wechseln:
```bash
cd Multi-Agent-System
```

2. Umgebungsvariablen konfigurieren:
```bash
# Backend
cp backend/.env.example backend/.env

# Frontend
cp frontend/.env.example frontend/.env
```

3. System starten:
```bash
docker-compose up -d
```

4. Anwendung öffnen:
- Frontend: http://localhost
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Manuelle Installation

#### Backend

```bash
cd backend

# Virtual Environment erstellen
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Dependencies installieren
pip install -r requirements.txt

# .env konfigurieren
cp .env.example .env

# Server starten
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend

```bash
cd frontend

# Dependencies installieren
npm install

# .env konfigurieren
cp .env.example .env

# Development Server starten
npm run dev
```

## Verwendung

1. **Dokumente hochladen**
   - Original-Dokument (PDF oder DOCX)
   - Übersetztes Dokument (PDF oder DOCX)

2. **LLM-Modelle auswählen**
   - Mindestens ein Modell muss ausgewählt sein
   - Mehrere Modelle ermöglichen besseren Konsens

3. **Analyse starten**
   - Klicken Sie auf "Analyse starten"
   - Die Analyse kann mehrere Minuten dauern

4. **Ergebnisse prüfen**
   - **Grün (OK)**: Keine Fehler gefunden
   - **Rot (Issue)**: Fehler wurden erkannt
   - Detailansicht zeigt Position, Beschreibung und Schweregrad

## API-Endpunkte

### GET `/api/v1/health`
Health Check

### GET `/api/v1/models`
Liste verfügbarer LLM-Modelle

### POST `/api/v1/analyze`
Übersetzungsanalyse starten

**Parameter:**
- `original_file`: Original-Dokument (multipart/form-data)
- `translated_file`: Übersetztes Dokument (multipart/form-data)
- `selected_models`: Komma-separierte Liste von Modellnamen

**Response:**
```json
{
  "results": [
    {
      "model": "qwen2.5:14b-instruct",
      "status": "ok",
      "message": "KEINE FEHLER",
      "issues": []
    }
  ],
  "summary": {
    "total_models": 3,
    "models_ok": 2,
    "models_with_issues": 1,
    "total_issues": 2,
    "consensus": "Mehrheit (2/3) fand keine Fehler"
  }
}
```

## Projektstruktur

```
Multi-Agent-System/
├── backend/
│   ├── app/
│   │   ├── api/           # API Routes
│   │   ├── core/          # Konfiguration
│   │   ├── models/        # Datenmodelle
│   │   └── services/      # Business Logic
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── components/    # React Komponenten
│   │   ├── services/      # API Services
│   │   ├── types/         # TypeScript Types
│   │   └── styles/        # CSS Styles
│   ├── package.json
│   ├── Dockerfile
│   └── .env.example
├── docs/
├── docker-compose.yml
└── README.md
```

## Konfiguration

### Backend (.env)

```env
# API Settings
API_V1_STR=/api/v1
PROJECT_NAME=Multi-LLM Translation QA System

# Ollama Settings
OLLAMA_BASE_URL=http://localhost:11434

# Available Models
AVAILABLE_MODELS=qwen2.5:14b-instruct,llama3.1:8b-instruct,mixtral:8x7b

# LLM Settings
LLM_TIMEOUT=120
LLM_TEMPERATURE=0.1
```

### Frontend (.env)

```env
VITE_API_BASE_URL=http://localhost:8000/api/v1
```

## Leitprinzipien

- **Einheitlicher Prompt**: Alle LLMs erhalten denselben Prompt
- **Einheitliches Format**: Alle Antworten folgen demselben JSON-Schema
- **Transparenz**: Volle Einsicht in alle Modellergebnisse
- **Fokus**: Nur semantische und grammatische Prüfung
- **Erweiterbarkeit**: Einfaches Hinzufügen neuer LLMs

## Was das System NICHT tut

- ❌ Keine Stil-Verbesserungen
- ❌ Keine alternativen Übersetzungen
- ❌ Keine Umschreibungen
- ❌ Keine subjektiven Bewertungen

## Entwicklung

### Tests ausführen

```bash
cd backend
pytest
```

### API-Dokumentation

Die interaktive API-Dokumentation ist verfügbar unter:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Fehlerbehebung

### Ollama-Verbindungsfehler

Stellen Sie sicher, dass Ollama läuft:
```bash
ollama serve
```

### Modelle nicht verfügbar

Prüfen Sie installierte Modelle:
```bash
ollama list
```

### Docker-Networking

Unter macOS/Windows verwendet Docker Compose `host.docker.internal` für die Verbindung zu Ollama auf dem Host.

## Lizenz

MIT License

## Kontakt

Bei Fragen oder Problemen erstellen Sie bitte ein Issue im Repository.
