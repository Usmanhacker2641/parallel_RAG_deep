from anthropic import AsyncAnthropic
from loguru import logger
from app.config import settings

client = AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"Claude generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars, kwargs: {kwargs}")
    
    try:
        response = await client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens", 512),
            temperature=kwargs.get("temperature", 0.7),
            top_p=kwargs.get("top_p", 0.9),
            messages=[{"role": "user", "content": prompt}]
        )
        
        result = response.content[0].text
        logger.info(f"Claude {model} response received: {len(result)} chars")
        return result
        
    except Exception as e:
        logger.error(f"Claude {model} error: {str(e)}")
        raise
