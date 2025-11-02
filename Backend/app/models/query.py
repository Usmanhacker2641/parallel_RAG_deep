from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from datetime import datetime
from loguru import logger

class QueryAnalysisResult(BaseModel):
    original_query: str
    cleaned_query: str
    entities: List[Dict[str, str]]
    question_type: str
    query_embedding: List[float]
    
class RetrievedChunk(BaseModel):
    rank: int
    chunk_id: str
    text: str
    source: str
    modality: str
    score: float
    
class LLMResponse(BaseModel):
    model: str
    response: str
    latency_ms: int
    status: str
    
class QueryRequest(BaseModel):
    query: str = Field(..., min_length=1, max_length=5000, description="User query text")
    models: List[str] = Field(default=["gpt-4"], description="List of LLM models to use")
    parameters: Dict[str, Any] = Field(default={}, description="Generation parameters")
    top_k: int = Field(default=5, ge=1, le=20, description="Number of chunks to retrieve")
    chunking_strategy: Optional[str] = Field(default="dbscan", description="Chunking strategy")
    
class QueryResponse(BaseModel):
    responses: List[Dict[str, Any]]
    retrieved_chunks: List[Dict[str, Any]]
    total_models: int
    query_analysis: Optional[Dict[str, Any]] = None
    metadata: Optional[Dict[str, Any]] = None
    
class IngestionRequest(BaseModel):
    chunking_strategy: str = Field(default="dbscan", description="Chunking strategy to use")
    chunk_size: int = Field(default=500, ge=100, le=2000, description="Chunk size for fixed chunking")
    overlap: int = Field(default=50, ge=0, le=500, description="Overlap for fixed chunking")
    epsilon: float = Field(default=0.5, ge=0.1, le=1.0, description="DBSCAN epsilon parameter")
    min_samples: int = Field(default=2, ge=1, le=10, description="DBSCAN min_samples parameter")
    
class IngestionResponse(BaseModel):
    document_id: str
    filename: str
    status: str
    chunks_created: int
    file_size: int
    mime_type: str
    processing_time_ms: Optional[int] = None
    error: Optional[str] = None

logger.info("Query models loaded")
