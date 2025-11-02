from fastapi import APIRouter
from typing import Dict, Any, List
from pydantic import BaseModel
from loguru import logger
from app.services.pipeline import (
    step4_query_analysis,
    step5_retrieval, 
    step6_prompt,
    step7_generation,
    step8_postprocessing,
    step9_logging
)

router = APIRouter()

class QueryRequest(BaseModel):
    query: str
    models: List[str] = ["gpt-4"]
    parameters: Dict[str, Any] = {}
    top_k: int = 5

@router.post("/")
async def query_rag(request: QueryRequest) -> Dict[str, Any]:
    logger.info(f"Received RAG query request: {request.query}")
    logger.debug(f"Models: {request.models}, top_k: {request.top_k}")
    
    # Step 4: Analyze query
    logger.info("Starting Step 4: Query Analysis")
    query_analysis = await step4_query_analysis.analyze_query(request.query)
    
    # Step 5: Retrieve chunks
    logger.info("Starting Step 5: Retrieval")
    retrieved_chunks = await step5_retrieval.retrieve(
        query_analysis["query_embedding"], 
        top_k=request.top_k
    )
    
    # Step 6: Construct prompt
    logger.info("Starting Step 6: Prompt Construction")
    prompt = step6_prompt.construct_prompt(request.query, retrieved_chunks)
    
    # Step 7: Generate responses
    logger.info("Starting Step 7: Generation")
    responses = await step7_generation.generate_responses(
        prompt, request.models, request.parameters
    )
    
    # Step 8: Postprocess
    logger.info("Starting Step 8: Postprocessing")
    result = step8_postprocessing.postprocess_responses(responses, retrieved_chunks)
    
    # Step 9: Log
    logger.info("Starting Step 9: Logging")
    await step9_logging.log_query(request.query, retrieved_chunks, responses, request.parameters)
    
    logger.info("RAG query pipeline complete")
    return result

