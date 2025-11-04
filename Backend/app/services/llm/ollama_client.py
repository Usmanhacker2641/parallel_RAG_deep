"""
Ollama Local LLM Client
Provides fallback to local models when API keys are not available
"""
import httpx
from typing import Optional, Dict, Any, List
from loguru import logger
import time


class OllamaClient:
    """Client for Ollama local LLM inference"""
    
    def __init__(self, base_url: str = "http://localhost:11434"):
        """
        Initialize Ollama client
        
        Args:
            base_url: Ollama API endpoint (default: http://localhost:11434)
        """
        self.base_url = base_url.rstrip('/')
        self.client = httpx.AsyncClient(timeout=120.0)
        logger.info(f"🏠 Ollama client initialized: {self.base_url}")
    
    async def check_availability(self) -> bool:
        """
        Check if Ollama is running and accessible
        
        Returns:
            bool: True if Ollama is available, False otherwise
        """
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            available = response.status_code == 200
            if available:
                logger.debug("✅ Ollama is available")
            else:
                logger.debug(f"❌ Ollama returned status {response.status_code}")
            return available
        except Exception as e:
            logger.debug(f"❌ Ollama not available: {e}")
            return False
    
    async def list_models(self) -> List[Dict[str, Any]]:
        """
        List all available models in Ollama
        
        Returns:
            List of model information
        """
        try:
            response = await self.client.get(f"{self.base_url}/api/tags")
            if response.status_code == 200:
                data = response.json()
                models = data.get("models", [])
                logger.info(f"📦 Found {len(models)} Ollama models")
                return models
            else:
                logger.warning(f"Failed to list models: {response.status_code}")
                return []
        except Exception as e:
            logger.error(f"Error listing Ollama models: {e}")
            return []
    
    async def check_model_installed(self, model: str) -> bool:
        """
        Check if a specific model is installed
        
        Args:
            model: Model name (e.g., "phi4-mini", "llama2")
            
        Returns:
            bool: True if model is installed
        """
        try:
            models = await self.list_models()
            model_names = [m.get("name", "").split(":")[0] for m in models]
            installed = model in model_names or any(model in name for name in model_names)
            
            if installed:
                logger.debug(f"✅ Model '{model}' is installed")
            else:
                logger.debug(f"❌ Model '{model}' not found. Available: {model_names[:5]}")
            
            return installed
        except Exception as e:
            logger.error(f"Error checking model: {e}")
            return False
    
    async def generate(
        self,
        model: str,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 2048,
        **kwargs
    ) -> str:
        """
        Generate text using Ollama
        
        Args:
            model: Model name (e.g., "phi4-mini", "llama2")
            prompt: Input prompt
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters
            
        Returns:
            Generated text response
            
        Raises:
            Exception: If generation fails
        """
        start_time = time.time()
        logger.info(f"🤖 Generating with Ollama model: {model}")
        logger.debug(f"Prompt length: {len(prompt)} chars, temp: {temperature}, max_tokens: {max_tokens}")
        
        # Check if Ollama is available
        if not await self.check_availability():
            error_msg = (
                "❌ Ollama is not running!\n\n"
                "Please start Ollama:\n"
                "  1. Open terminal/command prompt\n"
                "  2. Run: ollama serve\n"
                "  3. In another terminal, verify with: ollama list\n\n"
                "Or download Ollama from: https://ollama.ai"
            )
            logger.error(error_msg)
            raise Exception(error_msg)
        
        # Check if model is installed
        if not await self.check_model_installed(model):
            error_msg = (
                f"❌ Model '{model}' is not installed!\n\n"
                f"To install:\n"
                f"  1. Open terminal/command prompt\n"
                f"  2. Run: ollama pull {model}\n"
                f"  3. Wait for download to complete\n\n"
                f"Popular models:\n"
                f"  • ollama pull phi4-mini (Recommended, ~2GB)\n"
                f"  • ollama pull llama2 (~4GB)\n"
                f"  • ollama pull mistral (~4GB)\n"
                f"  • ollama pull codellama (~4GB)\n\n"
                f"Visit https://ollama.ai/library for more models"
            )
            logger.error(error_msg)
            raise Exception(error_msg)
        
        try:
            # Prepare request with proper system message handling
            payload = {
                "model": model,
                "stream": False,
                "options": {
                    "temperature": temperature,
                    "num_predict": max_tokens,
                }
            }
            
            # Handle RAG prompts with context - use system/message format for better context usage
            if "Context:" in prompt and "Question:" in prompt:
                logger.debug("Detected RAG prompt with context - using message format for better accuracy")
                
                # Extract context and question
                parts = prompt.split("Question:", 1)
                context_part = parts[0].replace("Context:", "").strip()
                question_part = parts[1].split("Answer:", 1)[0].strip() if "Answer:" in parts[1] else parts[1].strip()
                
                # Use message format with explicit system instruction
                payload["messages"] = [
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI assistant. You MUST use ONLY the information provided in the context below to answer questions. "
                            "Do not use any external knowledge or make assumptions beyond what is explicitly stated in the context. "
                            "If the answer is not in the context, say 'I cannot find this information in the provided context.'"
                        )
                    },
                    {
                        "role": "user",
                        "content": f"Context:\n{context_part}\n\nQuestion: {question_part}"
                    }
                ]
                # Remove prompt field when using messages
                logger.debug(f"Context length: {len(context_part)} chars, Question: {question_part[:100]}")
            else:
                # Regular prompt without context
                payload["prompt"] = prompt
            
            # Add any additional options
            if "top_p" in kwargs:
                payload["options"]["top_p"] = kwargs["top_p"]
            if "top_k" in kwargs:
                payload["options"]["top_k"] = kwargs["top_k"]
            
            # Make request to appropriate endpoint
            endpoint = f"{self.base_url}/api/chat" if "messages" in payload else f"{self.base_url}/api/generate"
            logger.debug(f"Sending request to Ollama: {endpoint}")
            
            response = await self.client.post(endpoint, json=payload)
            
            if response.status_code != 200:
                error_msg = f"Ollama API error: {response.status_code} - {response.text}"
                logger.error(error_msg)
                raise Exception(error_msg)
            
            # Parse response
            result = response.json()
            if "messages" in payload:
                # Chat format response
                generated_text = result.get("message", {}).get("content", "")
            else:
                # Generate format response
                generated_text = result.get("response", "")
            
            # Log metrics
            latency_ms = int((time.time() - start_time) * 1000)
            total_duration = result.get("total_duration", 0) / 1_000_000  # Convert to ms
            tokens_generated = result.get("eval_count", 0)
            tokens_per_second = tokens_generated / (total_duration / 1000) if total_duration > 0 else 0
            
            logger.info(
                f"✅ Ollama generation complete\n"
                f"   Model: {model}\n"
                f"   Latency: {latency_ms}ms\n"
                f"   Tokens: {tokens_generated}\n"
                f"   Speed: {tokens_per_second:.1f} tokens/sec\n"
                f"   Response length: {len(generated_text)} chars"
            )
            
            return generated_text
            
        except httpx.HTTPError as e:
            latency_ms = int((time.time() - start_time) * 1000)
            error_msg = f"HTTP error after {latency_ms}ms: {str(e)}"
            logger.error(f"❌ {error_msg}")
            raise Exception(error_msg)
        except Exception as e:
            latency_ms = int((time.time() - start_time) * 1000)
            error_msg = f"Generation failed after {latency_ms}ms: {str(e)}"
            logger.error(f"❌ {error_msg}")
            raise
    
    async def close(self):
        """Close the HTTP client"""
        await self.client.aclose()
        logger.debug("Ollama client closed")


# Singleton instance for lazy loading
_ollama_client: Optional[OllamaClient] = None


def get_ollama_client() -> OllamaClient:
    """Get or create Ollama client instance"""
    global _ollama_client
    if _ollama_client is None:
        _ollama_client = OllamaClient()
        logger.debug("Created Ollama client singleton")
    return _ollama_client


async def generate(model: str, prompt: str, **kwargs) -> str:
    """
    Generate text using Ollama (convenience function)
    
    Args:
        model: Model name
        prompt: Input prompt
        **kwargs: Additional generation parameters
        
    Returns:
        Generated text
    """
    client = get_ollama_client()
    return await client.generate(model=model, prompt=prompt, **kwargs)
