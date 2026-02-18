import asyncio
import json
import logging
from typing import List, Dict, Any
import httpx
from app.core.config import settings
from app.models.schemas import ModelResult, Issue, ModelStatus

logger = logging.getLogger(__name__)


class LLMOrchestrator:
    """
    Orchestriert die parallele Ausführung mehrerer LLM-Modelle über Ollama.
    Alle Modelle erhalten denselben einheitlichen Prompt.
    """

    # Einheitlicher System-Prompt für alle LLMs
    SYSTEM_PROMPT = """Du bist ein STRENGER Prüfer für Übersetzungen.

DEINE AUFGABE:
Prüfe NUR die ÜBERSETZUNG (den übersetzten Text) auf diese 3 Fehlertypen:
1. RECHTSCHREIBFEHLER in der Übersetzung: Tippfehler (z.B. "V AT" statt "VAT", "recieve" statt "receive")
2. GRAMMATIKFEHLER in der Übersetzung: Falsche Grammatik (z.B. "he go" statt "he goes")
3. BEDEUTUNGSFEHLER: Übersetzung bedeutet etwas ANDERES als Original (z.B. "hot" übersetzt als "cold")

KRITISCH - Prüfe NIEMALS den Originaltext:
- Der Originaltext kann Fehler haben - das ist NICHT dein Problem
- Schaue den Originaltext NUR an um die Bedeutung zu verstehen
- Melde KEINE Fehler im Originaltext

VERBOTEN - Melde NICHT:
- Unterschiedliche Satzstruktur (verschiedene Formulierungen sind OK)
- Unterschiedliche Wortwahl wenn Bedeutung gleich ist (Synonyme sind OK)
- "Die Formulierung sollte..." - NEIN! Keine Formulierungsvorschläge
- "Es wäre besser..." - NEIN! Keine Verbesserungsvorschläge
- Stilistische Unterschiede jeglicher Art

REGEL: Wenn die Übersetzung die gleiche Bedeutung hat und keine Tippfehler/Grammatikfehler enthält → status "ok"

Antwortformat (JSON):
Keine Fehler gefunden:
{
  "status": "ok",
  "message": "KEINE FEHLER",
  "issues": []
}

Fehler gefunden:
{
  "status": "issue",
  "message": "Kurze Zusammenfassung",
  "issues": [
    {
      "location": "Absatz X",
      "description": "Konkret: '[Fehlerhafte Stelle]' ist falsch weil [Grund]. Richtig wäre: '[Korrektur]'",
      "severity": "hoch"
    }
  ]
}

Antworte NUR mit JSON."""

    def __init__(self):
        self.base_url = settings.OLLAMA_BASE_URL
        self.timeout = settings.LLM_TIMEOUT
        self.temperature = settings.LLM_TEMPERATURE

    def create_prompt(self, original_text: str, translated_text: str) -> str:
        """
        Erstellt den einheitlichen Prompt für alle LLMs.

        Args:
            original_text: Originaltext
            translated_text: Übersetzter Text

        Returns:
            Formatierter Prompt
        """
        prompt = f"""AUFGABE: Prüfe die ÜBERSETZUNG (nicht das Original!) auf diese 3 Fehler:
1. RECHTSCHREIBFEHLER in der Übersetzung (Tippfehler wie "recieve" statt "receive")
2. GRAMMATIKFEHLER in der Übersetzung (falsche Grammatik wie "he go" statt "he goes")
3. BEDEUTUNGSFEHLER (Übersetzung bedeutet etwas ANDERES als Original)

WICHTIG:
- Prüfe NUR die ÜBERSETZUNG unten, nicht den Originaltext
- Ignoriere Formulierung und Stil komplett
- Wenn Bedeutung stimmt und keine Tipp-/Grammatikfehler → status "ok"

ORIGINALTEXT (nur zum Vergleich der Bedeutung):
{original_text}

ÜBERSETZUNG (DIESE prüfen!):
{translated_text}

Gib NUR JSON zurück."""

        return prompt

    async def call_ollama_model(
        self,
        model_name: str,
        prompt: str
    ) -> ModelResult:
        """
        Ruft ein einzelnes Ollama-Modell auf.

        Args:
            model_name: Name des Modells
            prompt: Der zu sendende Prompt

        Returns:
            ModelResult mit Prüfergebnis
        """
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                payload = {
                    "model": model_name,
                    "prompt": prompt,
                    "system": self.SYSTEM_PROMPT,
                    "stream": False,
                    "format": "json",
                    "options": {
                        "temperature": self.temperature
                    }
                }

                logger.info(f"Calling Ollama model: {model_name}")

                response = await client.post(
                    f"{self.base_url}/api/generate",
                    json=payload
                )

                response.raise_for_status()
                result = response.json()

                # Parse LLM response
                llm_response = result.get("response", "{}")

                try:
                    parsed_response = json.loads(llm_response)
                except json.JSONDecodeError:
                    logger.error(f"Failed to parse JSON from {model_name}: {llm_response}")
                    # Fallback: Create error result
                    return ModelResult(
                        model=model_name,
                        status=ModelStatus.ISSUE,
                        message="Fehler beim Parsen der Modellantwort",
                        issues=[
                            Issue(
                                location="System",
                                description="Das Modell hat kein valides JSON zurückgegeben",
                                severity="hoch"
                            )
                        ]
                    )

                # Convert to ModelResult
                status = parsed_response.get("status", "issue")
                message = parsed_response.get("message", "Keine Nachricht")
                issues_data = parsed_response.get("issues", [])

                issues = [
                    Issue(
                        location=issue.get("location", "Unbekannt"),
                        description=issue.get("description", "Keine Beschreibung"),
                        severity=issue.get("severity", "mittel")
                    )
                    for issue in issues_data
                ]

                return ModelResult(
                    model=model_name,
                    status=ModelStatus(status),
                    message=message,
                    issues=issues
                )

        except httpx.TimeoutException:
            logger.error(f"Timeout calling model {model_name}")
            return ModelResult(
                model=model_name,
                status=ModelStatus.ISSUE,
                message=f"Timeout nach {self.timeout} Sekunden",
                issues=[
                    Issue(
                        location="System",
                        description="Das Modell hat nicht rechtzeitig geantwortet",
                        severity="hoch"
                    )
                ]
            )
        except Exception as e:
            logger.error(f"Error calling model {model_name}: {str(e)}")
            return ModelResult(
                model=model_name,
                status=ModelStatus.ISSUE,
                message=f"Fehler beim Aufruf des Modells: {str(e)}",
                issues=[
                    Issue(
                        location="System",
                        description=str(e),
                        severity="hoch"
                    )
                ]
            )

    async def analyze_translation(
        self,
        original_text: str,
        translated_text: str,
        selected_models: List[str]
    ) -> List[ModelResult]:
        """
        Führt die parallele Analyse mit mehreren LLMs durch.

        Args:
            original_text: Originaltext
            translated_text: Übersetzter Text
            selected_models: Liste der zu verwendenden Modelle

        Returns:
            Liste von ModelResult-Objekten
        """
        # Create unified prompt
        prompt = self.create_prompt(original_text, translated_text)

        # Call all models in parallel
        tasks = [
            self.call_ollama_model(model, prompt)
            for model in selected_models
        ]

        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Handle any exceptions from gather
        final_results = []
        for i, result in enumerate(results):
            if isinstance(result, Exception):
                model_name = selected_models[i]
                logger.error(f"Exception for model {model_name}: {str(result)}")
                final_results.append(
                    ModelResult(
                        model=model_name,
                        status=ModelStatus.ISSUE,
                        message=f"Fehler: {str(result)}",
                        issues=[
                            Issue(
                                location="System",
                                description=str(result),
                                severity="hoch"
                            )
                        ]
                    )
                )
            else:
                final_results.append(result)

        return final_results
