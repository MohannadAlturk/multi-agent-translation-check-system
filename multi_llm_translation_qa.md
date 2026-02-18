Multi-LLM Translation Quality Assurance System (Semantic + Grammar Focus)
1. Ziel & Motivation
Dieses System dient der qualitativen Überprüfung von Übersetzungen auf Bedeutungsebene und Rechtschreibung/Grammatik. Alle LLMs sollen die gleiche Kontrolle ausführen, damit die Ergebnisse konsistent und vergleichbar sind.
Das System soll:
Zwei Dokumente entgegennehmen:
Originaltext (z. B. Deutsch)
Übersetzung (z. B. Englisch)
Mehrere lokal laufende LLMs parallel einsetzen
Bedeutungsfehler erkennen
Rechtschreib- und Grammatikfehler erkennen
Einheitliche Prompts und Ausgabeformate für alle LLMs
Transparente Übersicht für den Nutzer, was jedes Modell gemeldet hat
Grün anzeigen, wenn keine Fehler gefunden wurden
Das System ist kein Übersetzer, sondern ein Qualitätssicherungs- und Kontrollsystem.

2. Grundidee (High-Level)
Alle LLMs erhalten denselben Input und denselben Prompt. Jede LLM-Antwort wird nach einem einheitlichen Schema ausgegeben:
Wenn keine Fehler: Status ok / grün
Wenn Fehler gefunden: Detaillierte Liste mit Position, Art des Fehlers und Beschreibung
Dies ermöglicht eine vergleichbare, maschinenlesbare Übersicht aller Prüfergebnisse.

3. Was das System explizit NICHT tut
❌ Keine Stil-Verbesserungen
❌ Keine alternative Übersetzung
❌ Keine Umschreibungen
Nur:
✅ Bedeutung korrekt oder nicht
✅ Rechtschreib- und Grammatikprüfung

4. Technologiestack
4.1 Programmiersprache (Backend)
Python 3, FastAPI
4.2 LLM-Runtime
Ollama lokal
4.3 Eingesetzte LLMs (Reihenfolge & Rollen)
Qwen 2.5 (14B Instruct)
Llama 3.1 (8B Instruct)
Mistral / Mixtral 8x7B
Optional: DeepSeek für Fachtexte
Alle LLMs erhalten denselben Prompt und liefern die Ergebnisse im gleichen JSON-Format.

5. Architekturübersicht
Frontend (Web UI)
    |
    v
Backend API (Python / FastAPI)
    |
    v
Dokumentenverarbeitung
    |
    v
Text-Alignment (Absatz / Satz)
    |
    v
Parallelisierte LLM-Agenten (einheitlicher Prompt)
    |
    v
Ergebnis-Aggregator
    |
    v
Frontend-Ausgabe (Status pro Modell)


6. Dokumentenverarbeitung
PDF und DOCX
Absatz-/Satzweise Alignment
Struktur für präzise semantische und Grammatikprüfung erhalten

7. LLM-Agenten – Verhalten
7.1 System-Prompt (verpflichtend)
Du bist ein Prüfer für Übersetzungen.
Vergleiche Originaltext und Übersetzung.
Prüfe Bedeutung, Rechtschreibung und Grammatik.
Ignoriere Stil, Ton oder Lesbarkeit.
Antwortformat (einheitlich für alle LLMs):
Wenn keine Fehler: status: ok, message: KEINE FEHLER
Wenn Fehler gefunden: status: issue mit issues Array, das für jeden Fehler location, description und severity enthält.
7.2 Ausgabeformat (JSON)
{
  "model": "qwen2.5",
  "status": "ok | issue",
  "message": "KEINE FEHLER | Beschreibung",
  "issues": [
    {
      "location": "Absatz 3",
      "description": "Bedeutung geändert / Grammatikfehler",
      "severity": "hoch | mittel"
    }
  ]
}

Alle LLMs verwenden dasselbe Format, sodass Ergebnisse direkt vergleichbar sind.
Wenn keine Fehler: status: ok, message: KEINE FEHLER, issues: []

8. Aggregation & Bewertung
Ergebnisse aller LLMs sammeln
Übersicht pro Modell: Grün = ok, Rot = Fehler
Zusammenfassung: Welche Modelle haben Fehler gefunden, welche nicht
Alle Ergebnisse maschinenlesbar, um Weiterverarbeitung zu erleichtern

9. Frontend
React + TypeScript
Upload-Funktion für Original- und Übersetzungsdateien
Auswahl der aktiven LLMs
Start-Button
Dashboard: Status pro Modell + Detailansicht der gefundenen Fehler

10. Backend-API
POST /analyze
original_file
translated_file
selected_models
Response: JSON mit Fehlerübersicht aller Modelle, einheitlich formatiert

11. Deployment
Server lokal
Ollama installiert
Docker für Backend
Statisches Frontend oder via Nginx

12. Leitprinzipien
Einheitlicher Prompt für alle LLMs
Einheitliches Antwortformat
Volle Transparenz für den Nutzer
Keine automatische Korrektur oder Stil-Urteile
Erweiterbarkeit für neue LLMs

13. Erfolgskriterium
Nutzer sieht:
„Ich sehe genau, welches Modell welche semantischen oder Rechtschreib-/Grammatik-Fehler geprüft hat und welche Modelle alles richtig fanden.“


