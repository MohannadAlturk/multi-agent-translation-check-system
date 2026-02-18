from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # API Settings
    API_V1_STR: str = "/api/v1"
    PROJECT_NAME: str = "Multi-LLM Translation QA System"

    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Ollama Settings
    OLLAMA_BASE_URL: str = "http://localhost:11434"

    # Available Models (Laptop-freundlich: kleine, schnelle Modelle)
    AVAILABLE_MODELS: List[str] = [
        "llama3.2:3b",           # Sehr schnell, nur 3B Parameter
        "phi3:mini",             # Microsoft Phi-3, nur 3.8B Parameter
        "gemma2:2b",             # Google Gemma 2, sehr effizient
        "qwen2.5:3b"             # Qwen 2.5 3B, gute Qualität
    ]

    # File Upload Settings
    MAX_FILE_SIZE: int = 10 * 1024 * 1024  # 10MB
    ALLOWED_EXTENSIONS: List[str] = [".pdf", ".docx"]

    # LLM Settings
    LLM_TIMEOUT: int = 300  # seconds (5 minutes) - needed for model loading on first run
    LLM_TEMPERATURE: float = 0.1  # Low temperature for consistent results

    class Config:
        case_sensitive = True
        env_file = ".env"


settings = Settings()
