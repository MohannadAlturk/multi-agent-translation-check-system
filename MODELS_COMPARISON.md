# LLM-Modelle Vergleich

## Schnell-Referenz: Welches Modell für was?

### 🚀 Für schnelle Laptop-Tests

| Modell | Größe | RAM | Geschwindigkeit | Qualität | Use Case |
|--------|-------|-----|-----------------|----------|----------|
| **Gemma 2 (2B)** | 1.6 GB | 2-3 GB | ⚡⚡⚡⚡⚡ | ⭐⭐⭐ | Sehr schnelle Tests |
| **Llama 3.2 (3B)** | 2.0 GB | 3-4 GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Beste Balance |
| **Qwen 2.5 (3B)** | 1.9 GB | 3-4 GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐ | Mehrsprachig |
| **Phi-3 Mini** | 2.3 GB | 3-4 GB | ⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Beste Qualität klein |

### 🔥 Für leistungsstarke Hardware

| Modell | Größe | RAM | Geschwindigkeit | Qualität | Use Case |
|--------|-------|-----|-----------------|----------|----------|
| **Llama 3.1 (8B)** | 5.0 GB | 8-10 GB | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | Production-Ready |
| **Qwen 2.5 (14B)** | 8.0 GB | 12-16 GB | ⚡⚡ | ⭐⭐⭐⭐⭐ | Beste Mehrsprachigkeit |
| **Mixtral (8x7B)** | 26 GB | 32+ GB | ⚡ | ⭐⭐⭐⭐⭐ | Maximale Qualität |

## Detaillierte Modell-Profile

### Gemma 2 (2B) - Google

**Spezifikationen:**
- Parameter: 2 Milliarden
- Download: 1.6 GB
- RAM-Bedarf: 2-3 GB
- Geschwindigkeit: Sehr schnell (10-20 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Extrem schnell
- ✅ Sehr geringer RAM-Bedarf
- ✅ Gut bei einfachen Fehlern
- ✅ Mehrsprachig

**Schwächen:**
- ⚠️ Begrenzt bei komplexen semantischen Fehlern
- ⚠️ Manchmal zu generisch

**Beste für:**
- Schnelle erste Tests
- Offensichtliche Grammatikfehler
- Wenn Geschwindigkeit wichtiger als Tiefe ist

**Installation:**
```bash
ollama pull gemma2:2b
```

---

### Llama 3.2 (3B) - Meta

**Spezifikationen:**
- Parameter: 3 Milliarden
- Download: 2.0 GB
- RAM-Bedarf: 3-4 GB
- Geschwindigkeit: Sehr schnell (8-15 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Ausgewogenes Verhältnis Geschwindigkeit/Qualität
- ✅ Gut bei Grammatik UND Semantik
- ✅ Zuverlässig
- ✅ Mehrsprachig (50+ Sprachen)

**Schwächen:**
- ⚠️ Nicht so spezialisiert wie Phi-3

**Beste für:**
- Standard-Einsatz auf Laptop
- Balance zwischen Speed und Qualität
- Mehrsprachige Dokumente

**Installation:**
```bash
ollama pull llama3.2:3b
```

---

### Qwen 2.5 (3B) - Alibaba

**Spezifikationen:**
- Parameter: 3 Milliarden
- Download: 1.9 GB
- RAM-Bedarf: 3-4 GB
- Geschwindigkeit: Sehr schnell (8-15 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Exzellent bei asiatischen Sprachen
- ✅ Gute europäische Sprachen
- ✅ Strukturierter Output
- ✅ Folgt Instruktionen sehr genau

**Schwächen:**
- ⚠️ Manchmal zu konservativ (findet weniger Fehler)

**Beste für:**
- Chinesisch/Japanisch/Koreanisch ↔ Andere Sprachen
- Strukturierte Analysen
- Wenn präzise Fehlerberichte wichtig sind

**Installation:**
```bash
ollama pull qwen2.5:3b
```

---

### Phi-3 Mini (3.8B) - Microsoft

**Spezifikationen:**
- Parameter: 3.8 Milliarden
- Download: 2.3 GB
- RAM-Bedarf: 3-4 GB
- Geschwindigkeit: Sehr schnell (8-15 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Beste Qualität in der 3B-Klasse
- ✅ Exzellentes Reasoning
- ✅ Sehr gut bei subtilen Fehlern
- ✅ Findet auch semantische Nuancen

**Schwächen:**
- ⚠️ Etwas langsamer als Gemma 2
- ⚠️ Braucht etwas mehr RAM

**Beste für:**
- Wenn Qualität wichtiger als maximale Geschwindigkeit
- Komplexe Texte
- Geschäftsdokumente

**Installation:**
```bash
ollama pull phi3:mini
```

---

### Llama 3.1 (8B) - Meta

**Spezifikationen:**
- Parameter: 8 Milliarden
- Download: 5.0 GB
- RAM-Bedarf: 8-10 GB
- Geschwindigkeit: Mittel (5-10 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Production-Ready Qualität
- ✅ Sehr zuverlässig
- ✅ Gut bei langen Dokumenten
- ✅ Findet auch subtile Fehler

**Schwächen:**
- ⚠️ Benötigt 8+ GB RAM
- ⚠️ Langsamer auf Laptops

**Beste für:**
- Wichtige Dokumente
- Production-Umgebungen
- Wenn 8+ GB RAM verfügbar

**Installation:**
```bash
ollama pull llama3.1:8b-instruct
```

---

### Qwen 2.5 (14B) - Alibaba

**Spezifikationen:**
- Parameter: 14 Milliarden
- Download: 8.0 GB
- RAM-Bedarf: 12-16 GB
- Geschwindigkeit: Langsam (3-6 Tokens/Sek auf Laptop)

**Stärken:**
- ✅ Beste Mehrsprachigkeit
- ✅ Exzellente Semantik-Prüfung
- ✅ Findet auch sehr subtile Fehler
- ✅ Sehr detaillierte Fehlerberichte

**Schwächen:**
- ⚠️ Benötigt 12+ GB RAM
- ⚠️ Langsam ohne GPU

**Beste für:**
- Kritische Übersetzungen
- Mehrsprachige Projekte
- Wenn maximale Qualität benötigt

**Installation:**
```bash
ollama pull qwen2.5:14b-instruct
```

---

### Mixtral (8x7B) - Mistral AI

**Spezifikationen:**
- Parameter: 47 Milliarden (8 x 7B Experten)
- Download: 26 GB
- RAM-Bedarf: 32+ GB
- Geschwindigkeit: Sehr langsam ohne GPU (2-4 Tokens/Sek)

**Stärken:**
- ✅ Absolut beste Qualität
- ✅ Findet alle Fehlertypen
- ✅ Exzellente Detailtiefe
- ✅ Sehr zuverlässig

**Schwächen:**
- ⚠️ Benötigt 32+ GB RAM
- ⚠️ Sehr langsam auf CPU
- ⚠️ Großer Download

**Beste für:**
- Server mit viel RAM
- GPU-beschleunigte Systeme
- Maximale Qualitätsanforderungen

**Installation:**
```bash
ollama pull mixtral:8x7b
```

## Empfohlene Kombinationen

### 💻 Laptop (8 GB RAM)

**Option 1: Schnell & Zuverlässig**
```bash
ollama pull llama3.2:3b
ollama pull phi3:mini
```
- **RAM**: ~6 GB parallel
- **Speed**: Sehr schnell
- **Quality**: Gut

**Option 2: Maximum Speed**
```bash
ollama pull gemma2:2b
ollama pull llama3.2:3b
```
- **RAM**: ~5 GB parallel
- **Speed**: Blitzschnell
- **Quality**: Gut für einfache Fehler

### 💻 Laptop (16 GB RAM)

**Option 1: Beste Balance**
```bash
ollama pull llama3.2:3b
ollama pull phi3:mini
ollama pull qwen2.5:3b
```
- **RAM**: ~9 GB parallel
- **Speed**: Schnell
- **Quality**: Sehr gut

**Option 2: Mit einem großen Modell**
```bash
ollama pull llama3.1:8b-instruct
ollama pull phi3:mini
```
- **RAM**: ~11 GB parallel
- **Speed**: Moderat
- **Quality**: Exzellent

### 🖥️ Workstation (32+ GB RAM)

**Optimale Kombination**
```bash
ollama pull qwen2.5:14b-instruct
ollama pull llama3.1:8b-instruct
ollama pull phi3:mini
```
- **RAM**: ~20 GB parallel
- **Speed**: Moderat
- **Quality**: Beste Ergebnisse

## Benchmark: Geschwindigkeit vs. Qualität

```
Qualität
   ↑
   │ Mixtral 8x7B     ●
   │
   │ Qwen 2.5 14B     ●
   │
   │ Llama 3.1 8B     ●
   │
   │ Phi-3 Mini          ●
   │ Llama 3.2 3B        ●
   │ Qwen 2.5 3B         ●
   │
   │ Gemma 2 2B            ●
   │
   └──────────────────────────────→
      Schnell              Langsam
                Geschwindigkeit
```

## System-Anforderungen Übersicht

| RAM verfügbar | Empfohlene Modelle | Anzahl parallel |
|--------------|-------------------|-----------------|
| 8 GB | 2-3B Modelle | 2-3 |
| 16 GB | 2-8B Modelle | 2-3 |
| 32 GB | Alle Modelle | 3-4 |
| 64+ GB | Alle + Mixtral | 4+ |

## Quick Decision Guide

**Ich habe...**
- ✅ 8 GB RAM → Llama 3.2 (3B) + Phi-3 Mini
- ✅ 16 GB RAM → Llama 3.2 (3B) + Phi-3 Mini + Llama 3.1 (8B)
- ✅ 32 GB RAM → Qwen 2.5 (14B) + Llama 3.1 (8B) + Phi-3 Mini
- ✅ GPU → Alle großen Modelle sind brauchbar

**Ich will...**
- ⚡ Maximale Geschwindigkeit → Gemma 2 (2B)
- 🎯 Beste Balance → Llama 3.2 (3B) + Phi-3 Mini
- 💎 Maximale Qualität → Qwen 2.5 (14B) + Mixtral
- 🌍 Mehrsprachig → Qwen 2.5 (jede Größe)

**Mein Dokument ist...**
- 📄 1-3 Seiten → 2-3B Modelle
- 📄 5-10 Seiten → 3-8B Modelle
- 📄 20+ Seiten → 8-14B Modelle

## Update-Strategie

**Phase 1: Start mit kleinen Modellen**
```bash
ollama pull llama3.2:3b
ollama pull phi3:mini
```

**Phase 2: Upgrade wenn nötig**
```bash
ollama pull llama3.1:8b-instruct
```

**Phase 3: Für kritische Dokumente**
```bash
ollama pull qwen2.5:14b-instruct
```

So kannst du schrittweise upgraden, ohne sofort viel Speicher zu belegen!
