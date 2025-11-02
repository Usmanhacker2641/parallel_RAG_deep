from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from loguru import logger

class GenerationParameters(BaseModel):
    temperature: float = Field(default=0.7, ge=0.0, le=2.0, description="Sampling temperature")
    top_p: float = Field(default=0.9, ge=0.0, le=1.0, description="Nucleus sampling probability")
    frequency_penalty: float = Field(default=0.0, ge=-2.0, le=2.0, description="Frequency penalty")
    max_tokens: int = Field(default=512, ge=1, le=4096, description="Maximum tokens to generate")

class ModelSelection(BaseModel):
    model_name: str
    provider: str
    api_key: Optional[str] = None
    enabled: bool = True

class ChunkingConfig(BaseModel):
    strategy: str = Field(default="dbscan", description="Chunking strategy (fixed, semantic, dbscan)")
    chunk_size: int = Field(default=500, ge=100, le=2000)
    overlap: int = Field(default=50, ge=0, le=500)
    epsilon: float = Field(default=0.5, ge=0.1, le=1.0)
    min_samples: int = Field(default=2, ge=1, le=10)
    similarity_threshold: float = Field(default=0.7, ge=0.0, le=1.0)

class RetrievalConfig(BaseModel):
    top_k: int = Field(default=5, ge=1, le=20)
    similarity_metric: str = Field(default="cosine", description="Similarity metric (cosine, euclidean, dot)")
    include_metadata: bool = Field(default=True)
    cross_modal: bool = Field(default=False)

class PromptConfig(BaseModel):
    system_message: Optional[str] = None
    include_sources: bool = Field(default=True)
    max_context_tokens: int = Field(default=4000, ge=100, le=8000)
    citation_style: str = Field(default="numbered", description="Citation style (numbered, inline, none)")

logger.info("Query schemas loaded")
