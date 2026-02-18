# Schnellstart-Anleitung

## Voraussetzungen

1. **Docker & Docker Compose** installiert
2. **Ollama** installiert und laufend
3. **LLM-Modelle** heruntergeladen

### Ollama Setup

```bash
# 1. Ollama installieren
curl -fsSL https://ollama.ai/install.sh | sh

# 2. Ollama starten
ollama serve

# 3. Modelle herunterladen (in neuem Terminal)
# Laptop-freundliche kleine Modelle:
ollama pull llama3.2:3b
ollama pull phi3:mini
ollama pull gemma2:2b
ollama pull qwen2.5:3b

# Für leistungsstärkere Systeme (optional):
# ollama pull qwen2.5:14b-instruct
# ollama pull llama3.1:8b-instruct
```

## System starten

### Option 1: Mit Start-Script (empfohlen)

```bash
./start.sh
```

Das Script führt automatisch aus:
- ✅ Prüfung ob Docker installiert ist
- ✅ Prüfung ob Ollama läuft
- ✅ Erstellung von .env Dateien
- ✅ Start aller Services
- ✅ Anzeige der URLs

### Option 2: Manuell mit Docker Compose

```bash
# Umgebungsvariablen einrichten
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env

# Services starten
docker-compose up -d

# Logs anzeigen (optional)
docker-compose logs -f
```

## Anwendung nutzen

1. Öffnen Sie http://localhost im Browser
2. Laden Sie Ihr Originaldokument hoch (PDF oder DOCX)
3. Laden Sie die Übersetzung hoch
4. Wählen Sie die LLM-Modelle aus
5. Klicken Sie auf "Analyse starten"
6. Warten Sie auf die Ergebnisse (2-5 Minuten)

## System stoppen

### Option 1: Mit Stop-Script

```bash
./stop.sh
```

### Option 2: Manuell

```bash
docker-compose down
```

## Troubleshooting

### Backend startet nicht

```bash
# Logs prüfen
docker-compose logs backend

# Häufige Ursache: Ollama nicht erreichbar
# Lösung: Prüfen ob Ollama läuft
curl http://localhost:11434/api/tags
```

### Frontend zeigt Fehler

```bash
# Logs prüfen
docker-compose logs frontend

# Browser-Cache leeren und neu laden
```

### Modelle nicht verfügbar

```bash
# Installierte Modelle prüfen
ollama list

# Fehlende Modelle installieren (kleine Modelle für Laptop)
ollama pull llama3.2:3b
ollama pull phi3:mini
```

## Nächste Schritte

- 📖 Lesen Sie die [vollständige Dokumentation](README.md)
- 🏗️ Verstehen Sie die [Architektur](docs/ARCHITECTURE.md)
- 📘 Nutzen Sie das [Benutzerhandbuch](docs/USAGE.md)

## Häufige Fragen

**Q: Wie lange dauert die erste Analyse?**
A: 2-5 Minuten je nach Dokumentlänge und Anzahl der Modelle.

**Q: Kann ich das System ohne Docker nutzen?**
A: Ja, siehe README.md für manuelle Installation.

**Q: Welche Modelle sollte ich wählen?**
A: Für Laptop-Tests: Llama 3.2 (3B) und Phi-3 Mini. Für beste Ergebnisse: 2-3 Modelle parallel.

**Q: Werden meine Dokumente gespeichert?**
A: Nein, alle Daten werden nur im Arbeitsspeicher verarbeitet.
