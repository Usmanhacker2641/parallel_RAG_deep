from typing import List, Dict, Any
from loguru import logger

def postprocess_responses(responses: List[Dict[str, Any]], retrieved_chunks: List[Dict[str, Any]]) -> Dict[str, Any]:
    logger.info(f"Step 8 - Starting postprocessing for {len(responses)} responses")
    logger.debug(f"Retrieved chunks count: {len(retrieved_chunks)}")
    
    formatted_responses = []
    
    for idx, response in enumerate(responses):
        logger.debug(f"Processing response {idx+1}: model={response['model']}, status={response['status']}")
        
        sources = [chunk["source"] for chunk in retrieved_chunks]
        logger.debug(f"Mapped {len(sources)} sources to response")
        
        formatted_responses.append({
            "model": response["model"],
            "response": response["response"],
            "latency_ms": response["latency_ms"],
            "status": response["status"],
            "sources": sources
        })
        
        logger.debug(f"Formatted response for {response['model']}: {len(response['response'])} chars")
    
    result = {
        "responses": formatted_responses,
        "chunks": retrieved_chunks,  # Frontend expects 'chunks'
        "total_models": len(formatted_responses),
        "queryId": f"query_{hash(str(retrieved_chunks))}"  # Generate a query ID
    }
    
    logger.info(f"Step 8 - Postprocessing complete: {result['total_models']} formatted responses")
    return result

