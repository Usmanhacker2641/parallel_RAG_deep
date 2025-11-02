from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from loguru import logger

class FileUploadResponse(BaseModel):
    document_id: str
    filename: str
    file_size: int
    mime_type: str
    status: str
    uploaded_at: datetime

class ProcessingStatus(BaseModel):
    document_id: str
    status: str
    progress: float = Field(..., ge=0.0, le=100.0)
    current_step: str
    message: Optional[str] = None
    error: Optional[str] = None

class DocumentMetadata(BaseModel):
    document_id: str
    filename: str
    file_path: str
    mime_type: str
    file_size: int
    total_chunks: int
    embedding_dim: int
    chunking_strategy: str
    status: str
    uploaded_at: datetime
    processed_at: Optional[datetime] = None

class ChunkMetadata(BaseModel):
    chunk_id: str
    document_id: str
    chunk_index: int
    text: str
    modality: str
    source: str
    vector_id: Optional[int] = None
    created_at: datetime

logger.info("Ingestion schemas loaded")
