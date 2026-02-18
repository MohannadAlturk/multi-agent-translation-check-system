from typing import List, Dict, Any
from app.models.schemas import ModelResult, ModelStatus


class ResultAggregator:
    """
    Aggregiert und fasst die Ergebnisse aller LLM-Modelle zusammen.
    """

    @staticmethod
    def aggregate_results(results: List[ModelResult]) -> Dict[str, Any]:
        """
        Erstellt eine Zusammenfassung aller Modellergebnisse.

        Args:
            results: Liste von ModelResult-Objekten

        Returns:
            Dictionary mit Zusammenfassung
        """
        total_models = len(results)
        models_ok = sum(1 for r in results if r.status == ModelStatus.OK)
        models_with_issues = sum(1 for r in results if r.status == ModelStatus.ISSUE)

        # Sammle alle gefundenen Fehler
        all_issues = []
        for result in results:
            if result.issues:
                all_issues.extend([
                    {
                        "model": result.model,
                        "location": issue.location,
                        "description": issue.description,
                        "severity": issue.severity
                    }
                    for issue in result.issues
                ])

        # Kategorisiere Fehler nach Schweregrad
        high_severity_count = sum(
            1 for issue in all_issues if issue.get("severity") == "hoch"
        )
        medium_severity_count = sum(
            1 for issue in all_issues if issue.get("severity") == "mittel"
        )

        # Erstelle Liste der Modelle nach Status
        ok_models = [r.model for r in results if r.status == ModelStatus.OK]
        issue_models = [r.model for r in results if r.status == ModelStatus.ISSUE]

        summary = {
            "total_models": total_models,
            "models_ok": models_ok,
            "models_with_issues": models_with_issues,
            "ok_models": ok_models,
            "issue_models": issue_models,
            "total_issues": len(all_issues),
            "high_severity_issues": high_severity_count,
            "medium_severity_issues": medium_severity_count,
            "overall_status": "ok" if models_ok == total_models else "issues_found",
            "consensus": ResultAggregator._calculate_consensus(results)
        }

        return summary

    @staticmethod
    def _calculate_consensus(results: List[ModelResult]) -> str:
        """
        Berechnet den Konsens zwischen den Modellen.

        Args:
            results: Liste von ModelResult-Objekten

        Returns:
            String mit Konsens-Beschreibung
        """
        total = len(results)
        ok_count = sum(1 for r in results if r.status == ModelStatus.OK)
        issue_count = total - ok_count

        if ok_count == total:
            return "Alle Modelle fanden keine Fehler"
        elif issue_count == total:
            return "Alle Modelle fanden Fehler"
        elif ok_count > issue_count:
            return f"Mehrheit ({ok_count}/{total}) fand keine Fehler"
        else:
            return f"Mehrheit ({issue_count}/{total}) fand Fehler"

    @staticmethod
    def format_for_display(results: List[ModelResult], summary: Dict[str, Any]) -> Dict[str, Any]:
        """
        Formatiert die Ergebnisse für die Anzeige im Frontend.

        Args:
            results: Liste von ModelResult-Objekten
            summary: Zusammenfassungs-Dictionary

        Returns:
            Formatiertes Dictionary für Frontend
        """
        return {
            "results": [r.model_dump() for r in results],
            "summary": summary,
            "timestamp": None  # Kann bei Bedarf hinzugefügt werden
        }
