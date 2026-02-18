# Laptop-Setup (Leichtgewichtige Modelle)

## Übersicht

Diese Anleitung zeigt, wie du das System mit **kleinen, schnellen Modellen** auf deinem Laptop testest. Die Standard-Modelle (14B, 8B Parameter) wurden durch viel kleinere Modelle (2B-3B Parameter) ersetzt.

## Warum kleinere Modelle?

### Große Modelle (Original)
- ❌ Qwen 2.5 (14B): ~8 GB RAM
- ❌ Llama 3.1 (8B): ~5 GB RAM
- ❌ Mixtral (8x7B): ~26 GB RAM
- **Gesamt**: 39+ GB RAM benötigt

### Kleine Modelle (Laptop-freundlich)
- ✅ Llama 3.2 (3B): ~2 GB RAM
- ✅ Phi-3 Mini (3.8B): ~2.5 GB RAM
- ✅ Gemma 2 (2B): ~1.5 GB RAM
- ✅ Qwen 2.5 (3B): ~2 GB RAM
- **Gesamt**: ~8 GB RAM (läuft auf jedem modernen Laptop!)

## Schnellstart

### 1. Ollama installieren

```bash
# macOS/Linux
curl -fsSL https://ollama.ai/install.sh | sh

# Windows: Download von https://ollama.ai
```

### 2. Ollama starten

```bash
ollama serve
```

### 3. Kleine Modelle herunterladen

**Option A: Alle Modelle (empfohlen für beste Ergebnisse)**
```bash
ollama pull llama3.2:3b
ollama pull phi3:mini
ollama pull gemma2:2b
ollama pull qwen2.5:3b
```

**Option B: Nur 1-2 Modelle für schnelle Tests**
```bash
# Nur die besten zwei:
ollama pull llama3.2:3b
ollama pull phi3:mini
```

**Download-Größen:**
- llama3.2:3b: ~2 GB
- phi3:mini: ~2.3 GB
- gemma2:2b: ~1.6 GB
- qwen2.5:3b: ~1.9 GB
- **Gesamt**: ~8 GB

### 4. Modelle verifizieren

```bash
ollama list
```

Erwartete Ausgabe:
```
NAME               ID              SIZE    MODIFIED
llama3.2:3b        ...             2.0 GB  ...
phi3:mini          ...             2.3 GB  ...
gemma2:2b          ...             1.6 GB  ...
qwen2.5:3b         ...             1.9 GB  ...
```

### 5. System starten

```bash
# Mit Start-Script
./start.sh

# Oder manuell
docker-compose up -d
```

### 6. Testen

1. Öffne http://localhost
2. Lade ein kleines Test-Dokument hoch (1-2 Seiten)
3. Wähle 2-3 Modelle aus
4. Starte die Analyse

**Erwartete Geschwindigkeit:**
- 1 Seite, 2 Modelle: ~10-20 Sekunden
- 3 Seiten, 3 Modelle: ~30-45 Sekunden

## Modell-Übersicht

### Llama 3.2 (3B) - Meta
- **Größe**: 3B Parameter, ~2 GB
- **Stärken**: Sehr ausgewogen, gute Mehrsprachigkeit
- **Geschwindigkeit**: ⚡⚡⚡ Sehr schnell
- **Qualität**: ⭐⭐⭐⭐ Sehr gut

### Phi-3 Mini (3.8B) - Microsoft
- **Größe**: 3.8B Parameter, ~2.3 GB
- **Stärken**: Exzellentes Reasoning, gute Grammatik
- **Geschwindigkeit**: ⚡⚡⚡ Sehr schnell
- **Qualität**: ⭐⭐⭐⭐⭐ Ausgezeichnet

### Gemma 2 (2B) - Google
- **Größe**: 2B Parameter, ~1.6 GB
- **Stärken**: Extrem schnell, effizient
- **Geschwindigkeit**: ⚡⚡⚡⚡ Blitzschnell
- **Qualität**: ⭐⭐⭐ Gut

### Qwen 2.5 (3B) - Alibaba
- **Größe**: 3B Parameter, ~1.9 GB
- **Stärken**: Sehr gut bei mehreren Sprachen
- **Geschwindigkeit**: ⚡⚡⚡ Sehr schnell
- **Qualität**: ⭐⭐⭐⭐ Sehr gut

## Empfohlene Kombinationen

### Für schnelle Tests (2 Modelle)
```
✅ Llama 3.2 (3B)
✅ Phi-3 Mini
```
→ Beste Balance zwischen Geschwindigkeit und Qualität

### Für gründliche Prüfung (3 Modelle)
```
✅ Llama 3.2 (3B)
✅ Phi-3 Mini
✅ Qwen 2.5 (3B)
```
→ Guter Konsens, verschiedene Ansätze

### Für maximale Geschwindigkeit (2 Modelle)
```
✅ Gemma 2 (2B)
✅ Llama 3.2 (3B)
```
→ Sehr schnell, trotzdem gute Qualität

## System-Anforderungen

### Minimum
- **RAM**: 8 GB (für 2-3 Modelle)
- **CPU**: 4 Cores
- **Disk**: 10 GB frei
- **OS**: macOS, Linux, Windows

### Empfohlen
- **RAM**: 16 GB
- **CPU**: 6+ Cores
- **Disk**: 20 GB frei
- **GPU**: Optional (macht es noch schneller)

## Performance-Tipps

### 1. Nur benötigte Modelle laden

Wenn du nur mit 2 Modellen testen willst:
```bash
# Nur diese herunterladen:
ollama pull llama3.2:3b
ollama pull phi3:mini
```

### 2. CPU-Optimierung

Ollama nutzt standardmäßig alle CPU-Cores. Optimal bei:
- 4-6 Cores: 2 Modelle parallel
- 8+ Cores: 3-4 Modelle parallel

### 3. RAM-Management

Ollama entlädt automatisch ungenutzte Modelle nach 5 Minuten.

### 4. Kürzere Dokumente für Tests

Für erste Tests:
- ✅ 1-2 Seiten: Sehr schnell
- ⚠️ 5-10 Seiten: Moderat
- ❌ 20+ Seiten: Langsam mit kleinen Modellen

## Qualität vs. Große Modelle

### Was du erwarten kannst:

**Kleine Modelle (2-3B) sind gut für:**
- ✅ Offensichtliche Grammatikfehler
- ✅ Grobe Bedeutungsfehler
- ✅ Rechtschreibfehler
- ✅ Schnelle Qualitätsprüfung

**Große Modelle (8-14B) sind besser für:**
- ⚠️ Subtile semantische Nuancen
- ⚠️ Komplexe Fachterminologie
- ⚠️ Kulturelle Kontexte
- ⚠️ Sehr lange Dokumente

**Empfehlung:**
- **Tests & Entwicklung**: Kleine Modelle (diese Konfiguration)
- **Production & kritische Dokumente**: Große Modelle

## Troubleshooting

### "Out of Memory" Fehler

**Lösung 1**: Weniger Modelle verwenden
```bash
# Im Frontend nur 1-2 Modelle auswählen
```

**Lösung 2**: Andere Programme schließen
```bash
# RAM freigeben
```

**Lösung 3**: Kleineres Dokument testen
```bash
# Erst 1-2 Seiten testen
```

### Modelle laden sehr langsam

```bash
# Prüfe Ollama-Status
ollama ps

# Neustart
ollama serve
```

### "Model not found"

```bash
# Prüfe installierte Modelle
ollama list

# Fehlendes Modell installieren
ollama pull llama3.2:3b
```

## Upgrade zu großen Modellen

Wenn du später auf größere, leistungsstärkere Modelle umsteigen willst:

### 1. Große Modelle herunterladen
```bash
ollama pull qwen2.5:14b-instruct
ollama pull llama3.1:8b-instruct
```

### 2. Backend-Konfiguration anpassen

Editiere `backend/app/core/config.py`:
```python
AVAILABLE_MODELS: List[str] = [
    "qwen2.5:14b-instruct",
    "llama3.1:8b-instruct",
    "llama3.2:3b",  # Klein für schnelle Tests
]
```

### 3. System neu starten
```bash
docker-compose restart backend
```

## Vergleich: Klein vs. Groß

| Aspekt | Kleine Modelle (2-3B) | Große Modelle (8-14B) |
|--------|----------------------|---------------------|
| **RAM** | 8 GB ausreichend | 16-32 GB nötig |
| **Speed** | ⚡⚡⚡⚡ Sehr schnell | ⚡⚡ Langsamer |
| **Qualität** | ⭐⭐⭐ Gut | ⭐⭐⭐⭐⭐ Exzellent |
| **Fehler-Erkennung** | Grobe Fehler | Auch subtile Fehler |
| **Dokument-Länge** | Bis 5 Seiten ideal | Auch 20+ Seiten |
| **Use Case** | Tests, Entwicklung | Production, Kritisch |

## Nächste Schritte

1. ✅ Installiere Ollama
2. ✅ Lade 2-3 kleine Modelle herunter
3. ✅ Starte das System mit `./start.sh`
4. ✅ Teste mit einem kurzen Dokument (1-2 Seiten)
5. ✅ Prüfe die Ergebnisse
6. 📈 Bei Bedarf: Upgrade zu größeren Modellen

## Support

Bei Fragen oder Problemen:
- 📖 Siehe README.md
- 🏗️ Siehe ARCHITECTURE.md
- 💬 Erstelle ein Issue auf GitHub
