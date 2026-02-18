from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from typing import List
import logging

from app.services.document_processor import DocumentProcessor
from app.services.llm_orchestrator import LLMOrchestrator
from app.services.result_aggregator import ResultAggregator
from app.models.schemas import AnalysisResponse
from app.core.config import settings

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/health")
async def health_check():
    """
    Health check endpoint.
    """
    return {"status": "healthy", "service": "Multi-LLM Translation QA"}


@router.get("/models")
async def get_available_models():
    """
    Gibt die Liste verfügbarer LLM-Modelle zurück.
    """
    return {
        "models": settings.AVAILABLE_MODELS,
        "count": len(settings.AVAILABLE_MODELS)
    }


@router.post("/analyze", response_model=AnalysisResponse)
async def analyze_translation(
    original_file: UploadFile = File(..., description="Original document (PDF or DOCX)"),
    translated_file: UploadFile = File(..., description="Translated document (PDF or DOCX)"),
    selected_models: str = Form(..., description="Comma-separated list of model names")
):
    """
    Analysiert die Übersetzung mit den ausgewählten LLM-Modellen.

    Args:
        original_file: Original-Dokument (PDF oder DOCX)
        translated_file: Übersetztes Dokument (PDF oder DOCX)
        selected_models: Komma-separierte Liste von Modellnamen

    Returns:
        AnalysisResponse mit Ergebnissen aller Modelle
    """
    try:
        # Parse selected models
        models_list = [m.strip() for m in selected_models.split(",") if m.strip()]

        if not models_list:
            raise HTTPException(
                status_code=400,
                detail="Mindestens ein Modell muss ausgewählt werden"
            )

        # Validate models
        invalid_models = [m for m in models_list if m not in settings.AVAILABLE_MODELS]
        if invalid_models:
            raise HTTPException(
                status_code=400,
                detail=f"Ungültige Modelle: {', '.join(invalid_models)}"
            )

        logger.info(f"Starting analysis with models: {models_list}")

        # Step 1: Process documents
        logger.info("Processing documents...")
        doc_processor = DocumentProcessor()
        original_text, translated_text = await doc_processor.process_documents(
            original_file,
            translated_file
        )

        if not original_text or not translated_text:
            raise HTTPException(
                status_code=400,
                detail="Dokumente konnten nicht verarbeitet werden oder sind leer"
            )

        logger.info(f"Original text length: {len(original_text)} chars")
        logger.info(f"Translated text length: {len(translated_text)} chars")

        # Step 2: Run LLM analysis in parallel
        logger.info("Running LLM analysis...")
        orchestrator = LLMOrchestrator()
        results = await orchestrator.analyze_translation(
            original_text,
            translated_text,
            models_list
        )

        # Step 3: Aggregate results
        logger.info("Aggregating results...")
        aggregator = ResultAggregator()
        summary = aggregator.aggregate_results(results)

        logger.info(f"Analysis complete. Summary: {summary}")

        return AnalysisResponse(
            results=results,
            summary=summary
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Fehler bei der Analyse: {str(e)}"
        )
