from pydantic import BaseModel, Field
from typing import List, Dict, Any, Optional
from loguru import logger

class EvaluationMetrics(BaseModel):
    precision: float = Field(..., ge=0.0, le=1.0)
    recall: float = Field(..., ge=0.0, le=1.0)
    f1_score: float = Field(..., ge=0.0, le=1.0)
    mrr: Optional[float] = Field(None, ge=0.0, le=1.0, description="Mean Reciprocal Rank")
    ndcg: Optional[float] = Field(None, ge=0.0, le=1.0, description="Normalized Discounted Cumulative Gain")

class RelevanceJudgment(BaseModel):
    chunk_id: str
    is_relevant: bool
    relevance_score: Optional[float] = Field(None, ge=0.0, le=1.0)

class EvaluationRequest(BaseModel):
    query: str
    retrieved_chunks: List[Dict[str, Any]]
    ground_truth: List[RelevanceJudgment]
    metric: str = Field(default="f1", description="Metric to evaluate (precision, recall, f1, mrr, ndcg)")

class EvaluationResponse(BaseModel):
    query: str
    metrics: EvaluationMetrics
    retrieved_count: int
    relevant_count: int
    true_positives: int
    false_positives: int
    false_negatives: int

class FeedbackRequest(BaseModel):
    query_id: Optional[int] = None
    query: str
    model: str
    response: str
    rating: int = Field(..., ge=1, le=5, description="User rating 1-5")
    comment: Optional[str] = None
    is_helpful: bool = True

class FeedbackResponse(BaseModel):
    feedback_id: int
    status: str
    message: str

logger.info("Evaluation schemas loaded")
