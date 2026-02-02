from pydantic_settings import BaseSettings
from typing import Optional
import os

class Settings(BaseSettings):
    PROJECT_NAME: str = "Academic Chatbot"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str

    # Google Gemini API
    GOOGLE_API_KEY: str

    # ChromaDB settings
    CHROMA_PERSIST_DIRECTORY: str = "./chroma_db"

    # File upload settings
    UPLOAD_DIR: str = "./uploads"
    MAX_FILE_SIZE: int = 100 * 1024 * 1024  # 100MB
    ALLOWED_EXTENSIONS: list[str] = [".pdf", ".docx", ".txt", ".doc"]

    # Ingestion service settings
    INGESTION_SCRIPT_PATH: str = "../ingestion/text_processor/main.py"
    EMBEDDING_MODEL: str = "all-MiniLM-L6-v2"

    # LLM settings
    LLM_MODEL: str = "gemini-2.5-flash"
    LLM_TEMPERATURE: float = 0.7

    # Logging
    LOG_LEVEL: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()

# Create necessary directories
os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
os.makedirs(settings.CHROMA_PERSIST_DIRECTORY, exist_ok=True)
