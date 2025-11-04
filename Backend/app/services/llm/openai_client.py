import os
import json
from loguru import logger
from app.config import settings

try:
    from openai import AsyncOpenAI, OpenAIError, AuthenticationError, RateLimitError, APIConnectionError, APIStatusError
    from app.services.llm.api_key_manager import api_key_manager
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logger.warning("openai library not available")

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"OpenAI generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars")
    
    if not OPENAI_AVAILABLE:
        error_msg = "OpenAI library not available. Please install: pip install openai"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Get API key dynamically using centralized manager
    api_key = api_key_manager.get_key("openai")
    if not api_key:
        provider_info = api_key_manager.get_provider_info("openai")
        docs_url = provider_info.get("docs_url", "https://platform.openai.com/api-keys") if provider_info else "https://platform.openai.com/api-keys"
        error_msg = f"OpenAI API key not configured. Please add your API key in Settings. Get one at: {docs_url}"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Validate key format
    is_valid, validation_msg = api_key_manager.validate_key_format("openai", api_key)
    if not is_valid:
        error_msg = f"OpenAI API key format invalid: {validation_msg}"
        logger.warning(error_msg)
    
    # Create client with the API key
    client = AsyncOpenAI(api_key=api_key)
    logger.debug("OpenAI client initialized with API key")
    
    try:
        logger.info(f"Sending request to OpenAI {model}...")
        response = await client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=kwargs.get("temperature", 0.7),
            top_p=kwargs.get("top_p", 0.9),
            frequency_penalty=kwargs.get("frequency_penalty", 0.0),
            max_tokens=kwargs.get("max_tokens", 512)
        )
        
        result = response.choices[0].message.content
        logger.info(f"✓ OpenAI {model} response received: {len(result)} chars")
        logger.debug(f"Response preview: {result[:100]}...")
        
        # Log usage metrics
        if hasattr(response, 'usage'):
            logger.info(f"Usage - Prompt tokens: {response.usage.prompt_tokens}, Completion tokens: {response.usage.completion_tokens}, Total: {response.usage.total_tokens}")
        
        return result
        
    except AuthenticationError as e:
        error_msg = f"""❌ OpenAI Authentication Failed
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Invalid API Key
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your OpenAI API key is invalid or has been revoked.

🔧 How to fix:
1. Go to Settings → API Keys
2. Get a valid API key from: https://platform.openai.com/api-keys
3. Update your OpenAI API key
4. Try again

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except RateLimitError as e:
        # Check if it's quota exceeded or rate limit
        error_str = str(e).lower()
        if "quota" in error_str or "insufficient" in error_str or "balance" in error_str:
            error_msg = f"""❌ OpenAI Quota Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Your OpenAI account has insufficient credits
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your billing at: https://platform.openai.com/account/billing
2. Add payment method or purchase credits
3. Verify your usage limits

Error details: {str(e)}"""
        else:
            error_msg = f"""❌ OpenAI Rate Limit Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏱️ Too many requests sent to OpenAI
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Wait a few moments and try again
2. Consider implementing rate limiting in your application
3. Check your rate limits at: https://platform.openai.com/account/rate-limits

Error details: {str(e)}"""
        
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except APIConnectionError as e:
        error_msg = f"""❌ OpenAI Connection Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 Unable to connect to OpenAI servers
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your internet connection
2. Verify OpenAI service status: https://status.openai.com
3. Check if you're behind a firewall/proxy
4. Try again in a few moments

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
    
    except APIStatusError as e:
        error_msg = f"""❌ OpenAI API Status Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ HTTP {e.status_code}: {e.message}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Status Code: {e.status_code}
Message: {e.message}

🔧 Check:
• API key validity
• Request parameters
• Service status: https://status.openai.com

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except OpenAIError as e:
        error_msg = f"""❌ OpenAI API Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ OpenAI service error occurred
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Error: {str(e)}

🔧 How to fix:
1. Check service status: https://status.openai.com
2. Verify your request parameters
3. Try again in a few moments"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except Exception as e:
        error_msg = f"❌ OpenAI {model} unexpected error: {str(e)}"
        logger.error(error_msg, exc_info=True)
        raise Exception(error_msg)
