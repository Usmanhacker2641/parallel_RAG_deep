from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    APP_NAME: str = "RAG Multimodal System"
    DEBUG: bool = False
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    UPLOAD_DIR: str = "data/uploads"
    VECTOR_DB_PATH: str = "data/indexes"
    METADATA_PATH: str = "data/metadata"
    DATABASE_URL: str = "sqlite:///./data/metadata/rag_system.db"
    
    EMBEDDING_DIM: int = 384
    DEFAULT_CHUNK_SIZE: int = 500
    DEFAULT_TOP_K: int = 5
    DEFAULT_TEMPERATURE: float = 0.7
    
    OPENAI_API_KEY: str = ""
    GEMINI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()

