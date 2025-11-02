import openai
from loguru import logger
from app.config import settings

openai.api_key = settings.OPENAI_API_KEY

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"OpenAI generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars, kwargs: {kwargs}")
    
    try:
        response = await openai.ChatCompletion.acreate(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=kwargs.get("temperature", 0.7),
            top_p=kwargs.get("top_p", 0.9),
            frequency_penalty=kwargs.get("frequency_penalty", 0.0),
            max_tokens=kwargs.get("max_tokens", 512)
        )
        
        result = response.choices[0].message.content
        logger.info(f"OpenAI {model} response received: {len(result)} chars")
        return result
        
    except Exception as e:
        logger.error(f"OpenAI {model} error: {str(e)}")
        raise
