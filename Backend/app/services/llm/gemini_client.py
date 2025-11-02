import google.generativeai as genai
from loguru import logger
from app.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"Gemini generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars, kwargs: {kwargs}")
    
    try:
        model_instance = genai.GenerativeModel(model)
        
        generation_config = {
            "temperature": kwargs.get("temperature", 0.7),
            "top_p": kwargs.get("top_p", 0.9),
            "max_output_tokens": kwargs.get("max_tokens", 512),
        }
        
        response = await model_instance.generate_content_async(
            prompt,
            generation_config=generation_config
        )
        
        result = response.text
        logger.info(f"Gemini {model} response received: {len(result)} chars")
        return result
        
    except Exception as e:
        logger.error(f"Gemini {model} error: {str(e)}")
        raise
