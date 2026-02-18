# Benutzerhandbuch

## Schnellstart

### 1. System starten

```bash
# Mit Docker Compose
docker-compose up -d

# Oder manuell Backend + Frontend starten (siehe README.md)
```

### 2. Browser öffnen

Öffnen Sie http://localhost (oder http://localhost:5173 bei manuellem Start)

## Schritt-für-Schritt-Anleitung

### Schritt 1: Dokumente vorbereiten

**Unterstützte Formate:**
- PDF (.pdf)
- Microsoft Word (.docx)

**Empfehlungen:**
- Dokumente sollten strukturiert sein (Absätze)
- Originaltext und Übersetzung sollten ähnliche Struktur haben
- Maximale Dateigröße: 10 MB

### Schritt 2: Dokumente hochladen

1. Klicken Sie auf das erste Feld: **"Originaldokument"**
2. Wählen Sie Ihr Original-Dokument (z.B. Deutsch)
3. Klicken Sie auf das zweite Feld: **"Übersetzung"**
4. Wählen Sie die übersetzte Version (z.B. Englisch)

### Schritt 3: LLM-Modelle auswählen

**Verfügbare Modelle:**

- **Qwen 2.5 (14B)**: Sehr gut für mehrsprachige Texte
- **Llama 3.1 (8B)**: Schnell und zuverlässig
- **Mixtral 8x7B**: Exzellent für komplexe Texte
- **DeepSeek**: Spezialisiert auf technische Texte

**Empfehlungen:**

- **Minimum**: 2 Modelle für Konsens
- **Optimal**: 3-4 Modelle für beste Genauigkeit
- **Alle Modelle**: Maximale Sicherheit

### Schritt 4: Analyse starten

1. Klicken Sie auf **"Analyse starten"**
2. Warten Sie auf die Analyse (kann 2-5 Minuten dauern)
3. Ein Ladebildschirm zeigt den Fortschritt

### Schritt 5: Ergebnisse interpretieren

#### Zusammenfassung

Die Zusammenfassung zeigt:
- **Getestete Modelle**: Anzahl der verwendeten Modelle
- **Keine Fehler**: Wie viele Modelle keine Fehler fanden
- **Fehler gefunden**: Wie viele Modelle Fehler fanden
- **Gesamt Fehler**: Gesamtanzahl aller gefundenen Fehler
- **Schweregrad**: Verteilung nach hoch/mittel

**Konsens-Interpretation:**

- "Alle Modelle fanden keine Fehler" → ✅ Übersetzung ist sehr gut
- "Mehrheit fand keine Fehler" → ⚠️ Vereinzelte Probleme prüfen
- "Mehrheit fand Fehler" → ❌ Übersetzung sollte überarbeitet werden
- "Alle Modelle fanden Fehler" → ❌ Erhebliche Probleme vorhanden

#### Modellergebnisse

Jedes Modell zeigt:

**Grüne Box (Status: OK)**
- Modellname
- "KEINE FEHLER"-Badge
- Keine Issues

**Rote Box (Status: Issue)**
- Modellname
- "FEHLER"-Badge
- Liste der gefundenen Probleme

#### Issue-Details

Jedes Issue zeigt:
- **Location**: Wo der Fehler ist (z.B. "Absatz 3")
- **Severity**: Schweregrad (Hoch/Mittel)
- **Description**: Was das Problem ist

**Schweregrad-Bedeutung:**

- **Hoch**: Bedeutungsfehler, grobe Grammatikfehler
- **Mittel**: Kleinere Grammatikfehler, Rechtschreibfehler

## Typische Anwendungsfälle

### Use Case 1: Geschäftsdokumente prüfen

**Ziel**: Sicherstellen, dass eine Übersetzung die Bedeutung korrekt wiedergibt

**Vorgehen:**
1. Originaldokument (z.B. Vertrag) hochladen
2. Übersetzte Version hochladen
3. Alle verfügbaren Modelle auswählen
4. Ergebnisse prüfen
5. Bei "Hoch"-Fehlern: Professionelle Überprüfung empfohlen

### Use Case 2: Schnelle Qualitätsprüfung

**Ziel**: Schnelle Einschätzung der Übersetzungsqualität

**Vorgehen:**
1. Dokumente hochladen
2. 2 schnelle Modelle auswählen (Llama 3.1, Qwen 2.5)
3. Wenn beide OK → Gut
4. Wenn beide Fehler → Überarbeitung nötig

### Use Case 3: Technische Dokumentation

**Ziel**: Fachbegriffe und technische Korrektheit prüfen

**Vorgehen:**
1. Dokumente hochladen
2. DeepSeek + Mixtral auswählen
3. Besonderes Augenmerk auf semantische Fehler
4. Fachbegriffe manuell nachprüfen bei Unsicherheit

## Häufige Fragen

### Wie lange dauert eine Analyse?

**Faktoren:**
- Dokumentlänge (länger = mehr Zeit)
- Anzahl Modelle (mehr = mehr Zeit)
- Hardware (GPU = schneller)

**Typische Zeiten:**
- 1 Seite, 2 Modelle: ~30 Sekunden
- 5 Seiten, 3 Modelle: ~2 Minuten
- 10 Seiten, 4 Modelle: ~5 Minuten

### Warum finden verschiedene Modelle unterschiedliche Fehler?

LLMs haben unterschiedliche:
- Trainingsdaten
- Architekturen
- Stärken und Schwächen

Dies ist normal und sogar gewünscht - daher nutzen wir mehrere Modelle für robustere Ergebnisse.

### Was, wenn alle Modelle unterschiedliche Ergebnisse liefern?

Dies deutet auf:
- Grenzfälle oder ambige Formulierungen
- Komplexe sprachliche Konstruktionen
- Möglicherweise kulturelle/kontextuelle Faktoren

**Empfehlung**: Manuelle Prüfung durch menschlichen Übersetzer

### Ersetzt dieses System einen professionellen Übersetzer?

**Nein.** Das System ist ein Qualitätssicherungs-Tool, kein Ersatz für:
- Professionelle Übersetzungen
- Menschliches Urteilsvermögen
- Kulturelle Anpassungen
- Stilistische Verbesserungen

## Best Practices

### ✅ Do's

- Mehrere Modelle für wichtige Dokumente verwenden
- Issues mit "Hoch"-Schweregrad ernst nehmen
- Bei Unsicherheit: Professionelle Prüfung
- Strukturierte Dokumente verwenden
- Regelmäßig verschiedene Modellkombinationen testen

### ❌ Don'ts

- Nicht auf einzelnes Modell verlassen
- Stilistische Kritik nicht erwarten
- Keine 100%ige Garantie erwarten
- Nicht mit schlecht strukturierten Dokumenten verwenden
- Nicht für maschinelle Übersetzungen als einzige QA nutzen

## Fehlerbehebung

### "Fehler beim Laden der verfügbaren Modelle"

**Lösung**: Backend ist nicht erreichbar oder Ollama läuft nicht

```bash
# Prüfen Sie:
docker-compose ps  # Sind alle Container running?
ollama list        # Sind Modelle installiert?
```

### "Timeout nach X Sekunden"

**Lösung**: Dokument zu lang oder Modell zu langsam

**Optionen:**
- Kürzeres Dokument verwenden
- Schnelleres Modell wählen (Llama 3.1)
- Timeout in Backend-Config erhöhen

### "Fehler beim Parsen der Modellantwort"

**Lösung**: Modell hat kein valides JSON zurückgegeben

**Das System**:
- Erstellt automatisch Error-Result
- Blockiert nicht andere Modelle
- Loggt Fehler für Debugging

**Sie können**:
- Analyse mit anderen Modellen wiederholen
- Bug-Report erstellen mit Logs

## Support

Bei weiteren Fragen:
1. Prüfen Sie die README.md
2. Schauen Sie in ARCHITECTURE.md
3. Erstellen Sie ein Issue auf GitHub
