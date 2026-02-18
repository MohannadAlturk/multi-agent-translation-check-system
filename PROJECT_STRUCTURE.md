# Projektstruktur

## Vollständige Verzeichnisstruktur

```
Multi-Agent-System/
├── README.md                       # Haupt-Dokumentation
├── QUICKSTART.md                   # Schnellstart-Anleitung
├── PROJECT_STRUCTURE.md            # Diese Datei
├── multi_llm_translation_qa.md     # Original-Spezifikation
├── .gitignore                      # Git-Ignore-Regeln
├── .dockerignore                   # Docker-Ignore-Regeln
├── docker-compose.yml              # Docker Compose Konfiguration
├── start.sh                        # Start-Script
├── stop.sh                         # Stop-Script
│
├── backend/                        # Backend-Anwendung
│   ├── Dockerfile                  # Backend Docker-Image
│   ├── requirements.txt            # Python-Abhängigkeiten
│   ├── pyproject.toml             # Poetry-Konfiguration
│   ├── .env.example               # Beispiel-Umgebungsvariablen
│   │
│   ├── app/                       # Hauptanwendung
│   │   ├── __init__.py
│   │   ├── main.py                # FastAPI-Hauptdatei
│   │   │
│   │   ├── api/                   # API-Endpunkte
│   │   │   ├── __init__.py
│   │   │   └── routes.py          # API-Routen
│   │   │
│   │   ├── core/                  # Kernfunktionalität
│   │   │   ├── __init__.py
│   │   │   └── config.py          # Konfigurationsmanagement
│   │   │
│   │   ├── models/                # Datenmodelle
│   │   │   ├── __init__.py
│   │   │   └── schemas.py         # Pydantic-Schemas
│   │   │
│   │   └── services/              # Business Logic
│   │       ├── __init__.py
│   │       ├── document_processor.py    # PDF/DOCX-Verarbeitung
│   │       ├── llm_orchestrator.py      # LLM-Orchestrierung
│   │       └── result_aggregator.py     # Ergebnis-Aggregation
│   │
│   └── tests/                     # Tests
│       ├── __init__.py
│       └── test_api.py            # API-Tests
│
├── frontend/                      # Frontend-Anwendung
│   ├── Dockerfile                 # Frontend Docker-Image
│   ├── nginx.conf                 # Nginx-Konfiguration
│   ├── package.json               # NPM-Abhängigkeiten
│   ├── tsconfig.json              # TypeScript-Konfiguration
│   ├── tsconfig.node.json         # Node TypeScript-Konfiguration
│   ├── vite.config.ts             # Vite-Konfiguration
│   ├── index.html                 # HTML-Entry-Point
│   ├── .env.example               # Beispiel-Umgebungsvariablen
│   │
│   └── src/                       # Source Code
│       ├── main.tsx               # React-Entry-Point
│       ├── App.tsx                # Haupt-App-Komponente
│       ├── vite-env.d.ts          # Vite-Typen
│       │
│       ├── components/            # React-Komponenten
│       │   ├── UploadForm.tsx     # Upload-Formular
│       │   └── ResultsDashboard.tsx # Ergebnis-Dashboard
│       │
│       ├── services/              # API-Services
│       │   └── api.ts             # API-Client
│       │
│       ├── types/                 # TypeScript-Typen
│       │   └── index.ts           # Typ-Definitionen
│       │
│       └── styles/                # CSS-Styles
│           └── App.css            # Haupt-Styles
│
└── docs/                          # Dokumentation
    ├── ARCHITECTURE.md            # Architektur-Dokumentation
    └── USAGE.md                   # Benutzerhandbuch
```

## Datei-Übersicht

### Root-Level

| Datei | Beschreibung |
|-------|-------------|
| `README.md` | Vollständige Projekt-Dokumentation |
| `QUICKSTART.md` | Schnellstart-Anleitung für neue Benutzer |
| `docker-compose.yml` | Orchestrierung aller Services |
| `start.sh` | Automatisches Start-Script mit Prüfungen |
| `stop.sh` | Script zum Stoppen aller Services |
| `.gitignore` | Git-Ignore-Regeln für das Repository |
| `.dockerignore` | Docker-Ignore-Regeln für Builds |

### Backend (`backend/`)

#### Hauptdateien

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `app/main.py` | FastAPI-App mit CORS, Routing, Events | ~60 |
| `requirements.txt` | Python-Dependencies | ~10 |
| `Dockerfile` | Multi-Stage Docker Build | ~20 |

#### API Layer (`app/api/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `routes.py` | REST-Endpunkte für Health, Models, Analyze | ~100 |

#### Core Layer (`app/core/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `config.py` | Pydantic Settings für Konfiguration | ~40 |

#### Models Layer (`app/models/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `schemas.py` | Pydantic Models (Request/Response) | ~40 |

#### Services Layer (`app/services/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `document_processor.py` | PDF/DOCX-Extraktion und Alignment | ~120 |
| `llm_orchestrator.py` | Ollama-Integration, parallele LLM-Calls | ~200 |
| `result_aggregator.py` | Ergebnis-Zusammenfassung und Formatierung | ~80 |

#### Tests (`tests/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `test_api.py` | Unit-Tests für API-Endpunkte | ~30 |

### Frontend (`frontend/`)

#### Hauptdateien

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `src/main.tsx` | React-Entry-Point | ~10 |
| `src/App.tsx` | Haupt-App mit State-Management | ~80 |
| `package.json` | NPM-Dependencies | ~30 |
| `vite.config.ts` | Vite-Konfiguration mit Proxy | ~15 |
| `Dockerfile` | Multi-Stage Build (Node + Nginx) | ~20 |
| `nginx.conf` | Nginx-Konfiguration mit API-Proxy | ~30 |

#### Components (`src/components/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `UploadForm.tsx` | File-Upload, Model-Selection, Submission | ~150 |
| `ResultsDashboard.tsx` | Summary + Model Results Display | ~120 |

#### Services (`src/services/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `api.ts` | Axios-basierter API-Client | ~50 |

#### Types (`src/types/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `index.ts` | TypeScript-Interfaces | ~30 |

#### Styles (`src/styles/`)

| Datei | Beschreibung | Zeilen Code |
|-------|-------------|-------------|
| `App.css` | Komplettes CSS für die Anwendung | ~400 |

### Dokumentation (`docs/`)

| Datei | Beschreibung | Zeilen |
|-------|-------------|--------|
| `ARCHITECTURE.md` | Detaillierte Architektur-Dokumentation | ~300 |
| `USAGE.md` | Benutzerhandbuch mit Best Practices | ~350 |

## Code-Statistiken

### Backend
- **Gesamt**: ~800 Zeilen Python-Code
- **Services**: ~400 Zeilen (50%)
- **API/Config**: ~200 Zeilen (25%)
- **Models/Schemas**: ~80 Zeilen (10%)
- **Tests**: ~30 Zeilen (4%)

### Frontend
- **Gesamt**: ~850 Zeilen TypeScript/JavaScript
- **Components**: ~270 Zeilen (32%)
- **Styles**: ~400 Zeilen CSS (47%)
- **Services/Types**: ~80 Zeilen (9%)
- **Config**: ~100 Zeilen (12%)

### Dokumentation
- **Gesamt**: ~1000 Zeilen Markdown
- **README**: ~300 Zeilen
- **ARCHITECTURE**: ~300 Zeilen
- **USAGE**: ~350 Zeilen
- **QUICKSTART**: ~50 Zeilen

## Technologie-Übersicht

### Backend-Stack
- **Framework**: FastAPI 0.109.0
- **Server**: Uvicorn 0.27.0
- **Data Validation**: Pydantic 2.5.3
- **HTTP Client**: httpx 0.26.0
- **Document Processing**: PyPDF2 3.0.1, python-docx 1.1.0
- **Python Version**: 3.11+

### Frontend-Stack
- **Framework**: React 18.2.0
- **Language**: TypeScript 5.3.3
- **Build Tool**: Vite 5.0.12
- **HTTP Client**: Axios 1.6.5
- **Web Server**: Nginx (Alpine)

### Infrastructure
- **Containerization**: Docker + Docker Compose
- **LLM Runtime**: Ollama
- **Reverse Proxy**: Nginx

## Abhängigkeiten

### Backend Python Packages
```
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-multipart==0.0.6
pydantic==2.5.3
pydantic-settings==2.1.0
httpx==0.26.0
PyPDF2==3.0.1
python-docx==1.1.0
python-dotenv==1.0.0
```

### Frontend NPM Packages
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "axios": "^1.6.5"
  },
  "devDependencies": {
    "@types/react": "^18.2.48",
    "@types/react-dom": "^18.2.18",
    "@vitejs/plugin-react": "^4.2.1",
    "typescript": "^5.3.3",
    "vite": "^5.0.12"
  }
}
```

## Wichtige Konzepte

### Modulare Architektur
- Klare Trennung zwischen Layers (API, Services, Models)
- Wiederverwendbare Komponenten
- Einfache Erweiterbarkeit

### Type Safety
- Pydantic-Schemas im Backend
- TypeScript im Frontend
- Konsistente Datenmodelle

### Asynchrone Verarbeitung
- AsyncIO für parallele LLM-Calls
- Non-blocking I/O
- Effiziente Ressourcennutzung

### Containerisierung
- Docker für konsistente Deployments
- Docker Compose für lokale Entwicklung
- Multi-Stage Builds für optimierte Images

## Nächste Schritte für Entwickler

1. **Verstehen Sie die Architektur**: Lesen Sie `docs/ARCHITECTURE.md`
2. **Erkunden Sie den Code**: Beginnen Sie mit `backend/app/main.py` und `frontend/src/App.tsx`
3. **Testen Sie lokal**: Nutzen Sie `./start.sh` für schnellen Start
4. **Erweitern Sie das System**: Fügen Sie neue Modelle oder Features hinzu
5. **Dokumentieren Sie Änderungen**: Aktualisieren Sie relevante Markdown-Dateien
