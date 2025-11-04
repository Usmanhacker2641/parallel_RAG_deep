import asyncio
import time
from typing import List, Dict, Any
from loguru import logger

class LLMOrchestrator:
    def __init__(self):
        logger.debug("Initializing LLM orchestrator")
        self.clients = {}
        self._clients_loaded = False
        
    def _load_clients(self):
        """Lazy load LLM clients only when needed"""
        if not self._clients_loaded:
            try:
                from app.services.llm import openai_client, gemini_client, claude_client
                self.clients = {
                    "gpt-4": openai_client,
                    "gpt-3.5-turbo": openai_client,
                    "gemini-pro": gemini_client,
                    "claude-3-sonnet": claude_client
                }
                logger.info(f"Orchestrator initialized with {len(self.clients)} model mappings")
            except Exception as e:
                logger.warning(f"Some LLM clients could not be loaded: {e}")
            self._clients_loaded = True
    
    async def generate_parallel(self, prompt: str, models: List[str], **kwargs) -> List[Dict[str, Any]]:
        # Lazy load clients on first use
        if not self._clients_loaded:
            self._load_clients()
            
        logger.info(f"Starting parallel generation for {len(models)} models")
        logger.debug(f"Prompt length: {len(prompt)} characters")
        logger.debug(f"Generation kwargs: {kwargs}")
        
        tasks = []
        
        for model in models:
            if model in self.clients:
                logger.debug(f"Creating task for model: {model}")
                task = self._generate_single(
                    client=self.clients[model],
                    model=model,
                    prompt=prompt,
                    **kwargs
                )
                tasks.append(task)
            else:
                logger.warning(f"Model {model} not found in client mappings")
        
        logger.info(f"Executing {len(tasks)} tasks in parallel")
        results = await asyncio.gather(*tasks, return_exceptions=True)
        logger.debug(f"Parallel execution complete: {len(results)} results")
        
        responses = []
        for idx, result in enumerate(results):
            if isinstance(result, Exception):
                logger.error(f"Task {idx} failed with exception: {result}")
            else:
                responses.append(result)
                logger.debug(f"Task {idx} succeeded: {result['model']} - {result['status']}")
        
        logger.info(f"Parallel generation complete: {len(responses)}/{len(results)} successful")
        return responses
    
    async def _generate_single(self, client, model, prompt, **kwargs) -> Dict[str, Any]:
        logger.debug(f"Starting generation for model: {model}")
        start_time = time.time()
        
        try:
            response = await client.generate(model=model, prompt=prompt, **kwargs)
            latency_ms = int((time.time() - start_time) * 1000)
            
            logger.info(f"Model {model} succeeded in {latency_ms}ms")
            logger.debug(f"Response length: {len(response)} characters")
            
            return {
                "model": model,
                "response": response,
                "latency_ms": latency_ms,
                "status": "success"
            }
        except Exception as e:
            latency_ms = int((time.time() - start_time) * 1000)
            logger.error(f"Model {model} failed after {latency_ms}ms: {str(e)}")
            
            return {
                "model": model,
                "response": f"Error: {str(e)}",
                "latency_ms": latency_ms,
                "status": "failed"
            }
