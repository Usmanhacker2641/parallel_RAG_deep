from typing import List, Dict, Any
from loguru import logger
from app.services.llm.orchestrator import LLMOrchestrator

async def generate_responses(prompt: str, models: List[str], parameters: Dict[str, Any]) -> List[Dict[str, Any]]:
    logger.info(f"Step 7 - Starting parallel generation with {len(models)} models")
    logger.debug(f"Models: {models}")
    logger.debug(f"Parameters: {parameters}")
    logger.debug(f"Prompt length: {len(prompt)} characters")
    
    orchestrator = LLMOrchestrator()
    logger.debug("LLM orchestrator initialized")
    
    temperature = parameters.get("temperature", 0.7)
    top_p = parameters.get("top_p", 0.9)
    frequency_penalty = parameters.get("frequency_penalty", 0.0)
    max_tokens = parameters.get("max_tokens", 512)
    
    logger.info(f"Generating with temp={temperature}, top_p={top_p}, max_tokens={max_tokens}")
    
    responses = await orchestrator.generate_parallel(
        prompt=prompt,
        models=models,
        temperature=temperature,
        top_p=top_p,
        frequency_penalty=frequency_penalty,
        max_tokens=max_tokens
    )
    
    logger.info(f"Step 7 - Generation complete: {len(responses)} responses received")
    for resp in responses:
        logger.debug(f"Model {resp['model']}: status={resp['status']}, latency={resp['latency_ms']}ms")
    
    return responses

