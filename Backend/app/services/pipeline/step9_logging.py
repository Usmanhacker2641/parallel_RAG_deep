from typing import Dict, Any
from loguru import logger

async def log_query(
    query: str,
    retrieved_chunks: list,
    responses: list,
    parameters: Dict[str, Any]
):
    logger.info("Step 9 - Starting query logging")
    logger.info(f"Query: {query}")
    logger.info(f"Parameters: {parameters}")
    logger.info(f"Retrieved chunks: {len(retrieved_chunks)}")
    logger.info(f"Responses: {len(responses)}")
    
    for idx, chunk in enumerate(retrieved_chunks):
        logger.debug(f"Chunk {idx+1}: score={chunk.get('score', 'N/A')}, source={chunk.get('source', 'N/A')}")
    
    for response in responses:
        logger.info(f"Model {response['model']}: {response['latency_ms']}ms, Status: {response['status']}")
        logger.debug(f"Response preview: {response['response'][:100]}...")
    
    logger.info("Step 9 - Query logging complete")

