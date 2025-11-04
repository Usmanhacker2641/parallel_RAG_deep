from typing import List, Dict, Any
from loguru import logger
from app.services.llm.orchestrator import LLMOrchestrator
from app.services.llm.ollama_client import get_ollama_client
from app.services.llm.api_key_manager import APIKeyManager
import time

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
    
    responses = []
    api_models = []
    ollama_models = []
    
    # Separate Ollama models from API models
    for model in models:
        if model in ["phi4-mini", "llama2", "mistral", "phi4", "phi"] or "ollama/" in model:
            # Extract actual model name if it has ollama/ prefix
            actual_model = model.replace("ollama/", "")
            ollama_models.append(actual_model)
            logger.debug(f"Detected Ollama model: {actual_model}")
        else:
            api_models.append(model)
            logger.debug(f"Detected API model: {model}")
    
    # Generate with API models if any
    if api_models:
        logger.info(f"Generating with {len(api_models)} API models")
        api_responses = await orchestrator.generate_parallel(
            prompt=prompt,
            models=api_models,
            temperature=temperature,
            top_p=top_p,
            frequency_penalty=frequency_penalty,
            max_tokens=max_tokens
        )
        responses.extend(api_responses)
    
    # Generate with Ollama models if any
    if ollama_models:
        logger.info(f"Generating with {len(ollama_models)} Ollama models")
        ollama_client = get_ollama_client()
        
        if await ollama_client.check_availability():
            for model in ollama_models:
                if await ollama_client.check_model_installed(model):
                    start_time = time.time()
                    try:
                        ollama_response = await ollama_client.generate(
                            model=model,
                            prompt=prompt,
                            temperature=temperature,
                            max_tokens=max_tokens,
                            top_p=top_p
                        )
                        latency_ms = int((time.time() - start_time) * 1000)
                        
                        responses.append({
                            "model": f"ollama/{model}",
                            "response": ollama_response,
                            "latency_ms": latency_ms,
                            "status": "success",
                            "is_fallback": False
                        })
                        logger.info(f"✅ Ollama generation successful: {model} ({latency_ms}ms)")
                    except Exception as e:
                        logger.error(f"❌ Ollama generation failed for {model}: {e}")
                        responses.append({
                            "model": f"ollama/{model}",
                            "response": f"Ollama error: {str(e)}",
                            "latency_ms": int((time.time() - start_time) * 1000),
                            "status": "failed",
                            "is_fallback": False
                        })
                else:
                    logger.warning(f"⚠️ Ollama model '{model}' not installed. Run: ollama pull {model}")
                    responses.append({
                        "model": f"ollama/{model}",
                        "response": f"Model '{model}' not installed. Run: ollama pull {model}",
                        "latency_ms": 0,
                        "status": "failed",
                        "is_fallback": False
                    })
        else:
            logger.warning("⚠️ Ollama is not running")
            for model in ollama_models:
                responses.append({
                    "model": f"ollama/{model}",
                    "response": "Ollama is not running. Please start Ollama: ollama serve",
                    "latency_ms": 0,
                    "status": "failed",
                    "is_fallback": False
                })
    
    # Check if all responses failed
    all_failed = all(resp.get("status") == "failed" for resp in responses)
    
    # If all failed or no responses, try Ollama fallback
    if not responses or all_failed:
        logger.warning("⚠️ All API models failed or no responses. Trying Ollama fallback...")
        
        try:
            ollama_client = get_ollama_client()
            
            # Check if Ollama is available
            if await ollama_client.check_availability():
                logger.info("✅ Ollama is available! Using local model as fallback")
                
                # Try phi4-mini first (recommended), then fallback to other models
                fallback_models = ["phi4-mini", "phi4", "llama2", "mistral", "phi"]
                ollama_model = None
                
                for model in fallback_models:
                    if await ollama_client.check_model_installed(model):
                        ollama_model = model
                        logger.info(f"🎯 Found installed Ollama model: {model}")
                        break
                
                if ollama_model:
                    start_time = time.time()
                    try:
                        ollama_response = await ollama_client.generate(
                            model=ollama_model,
                            prompt=prompt,
                            temperature=temperature,
                            max_tokens=max_tokens,
                            top_p=top_p
                        )
                        latency_ms = int((time.time() - start_time) * 1000)
                        
                        # Add Ollama response to results
                        responses.append({
                            "model": f"ollama/{ollama_model}",
                            "response": ollama_response,
                            "latency_ms": latency_ms,
                            "status": "success",
                            "is_fallback": True
                        })
                        logger.info(f"✅ Ollama fallback successful: {ollama_model} ({latency_ms}ms)")
                    except Exception as e:
                        logger.error(f"❌ Ollama generation failed: {e}")
                        responses.append({
                            "model": f"ollama/{ollama_model}",
                            "response": f"Ollama error: {str(e)}",
                            "latency_ms": int((time.time() - start_time) * 1000),
                            "status": "failed",
                            "is_fallback": True
                        })
                else:
                    logger.warning(
                        "⚠️ No Ollama models installed.\n"
                        "To use local fallback, run: ollama pull phi4-mini"
                    )
            else:
                logger.warning(
                    "⚠️ Ollama is not running.\n"
                    "To use local fallback:\n"
                    "  1. Download from: https://ollama.ai\n"
                    "  2. Run: ollama serve\n"
                    "  3. Run: ollama pull phi4-mini"
                )
        except Exception as e:
            logger.error(f"❌ Ollama fallback error: {e}")
    
    logger.info(f"Step 7 - Generation complete: {len(responses)} responses received")
    for resp in responses:
        fallback_marker = " (FALLBACK)" if resp.get("is_fallback") else ""
        logger.debug(f"Model {resp['model']}{fallback_marker}: status={resp['status']}, latency={resp['latency_ms']}ms")
    
    return responses

