from pydantic import BaseModel, Field
from typing import List, Optional
from enum import Enum


class ModelStatus(str, Enum):
    OK = "ok"
    ISSUE = "issue"


class Issue(BaseModel):
    location: str = Field(..., description="Position des Fehlers (z.B. 'Absatz 3')")
    description: str = Field(..., description="Beschreibung des Fehlers")
    severity: str = Field(..., description="Schweregrad: 'hoch' oder 'mittel'")


class ModelResult(BaseModel):
    model: str = Field(..., description="Name des LLM-Modells")
    status: ModelStatus = Field(..., description="Status: 'ok' oder 'issue'")
    message: str = Field(..., description="KEINE FEHLER oder Beschreibung")
    issues: List[Issue] = Field(default_factory=list, description="Liste der gefundenen Fehler")


class AnalysisRequest(BaseModel):
    selected_models: List[str] = Field(..., description="Liste der zu verwendenden LLM-Modelle")


class AnalysisResponse(BaseModel):
    results: List[ModelResult] = Field(..., description="Ergebnisse aller LLM-Modelle")
    summary: dict = Field(..., description="Zusammenfassung der Analyse")
