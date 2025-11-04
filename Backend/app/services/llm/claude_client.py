import os
import json
from loguru import logger
from app.config import settings

try:
    from anthropic import AsyncAnthropic, AuthenticationError, RateLimitError, APIError, APIConnectionError, APIStatusError
    from app.services.llm.api_key_manager import api_key_manager
    ANTHROPIC_AVAILABLE = True
except ImportError:
    ANTHROPIC_AVAILABLE = False
    logger.warning("anthropic library not available")

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"Claude generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars")
    
    if not ANTHROPIC_AVAILABLE:
        error_msg = "Anthropic library not available. Please install: pip install anthropic"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Get API key dynamically using centralized manager
    api_key = api_key_manager.get_key("anthropic")
    if not api_key:
        provider_info = api_key_manager.get_provider_info("anthropic")
        docs_url = provider_info.get("docs_url", "https://console.anthropic.com/account/keys") if provider_info else "https://console.anthropic.com/account/keys"
        error_msg = f"Anthropic API key not configured. Please add your API key in Settings. Get one at: {docs_url}"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Validate key format
    is_valid, validation_msg = api_key_manager.validate_key_format("anthropic", api_key)
    if not is_valid:
        error_msg = f"Anthropic API key format invalid: {validation_msg}"
        logger.warning(error_msg)
    
    # Create client with the API key
    client = AsyncAnthropic(api_key=api_key)
    logger.debug("Anthropic client initialized with API key")
    
    try:
        logger.info(f"Sending request to Claude {model}...")
        response = await client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens", 512),
            temperature=kwargs.get("temperature", 0.7),
            top_p=kwargs.get("top_p", 0.9),
            messages=[{"role": "user", "content": prompt}]
        )
        
        result = response.content[0].text
        logger.info(f"✓ Claude {model} response received: {len(result)} chars")
        logger.debug(f"Response preview: {result[:100]}...")
        
        # Log usage metrics
        if hasattr(response, 'usage'):
            logger.info(f"Usage - Input tokens: {response.usage.input_tokens}, Output tokens: {response.usage.output_tokens}")
        
        return result
        
    except AuthenticationError as e:
        error_msg = f"""❌ Claude Authentication Failed
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Invalid API Key
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your Anthropic API key is invalid or has been revoked.

🔧 How to fix:
1. Go to Settings → API Keys
2. Get your API key from: https://console.anthropic.com/account/keys
3. Update your Anthropic API key
4. Try again

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except RateLimitError as e:
        # Check if it's quota exceeded or rate limit
        error_str = str(e).lower()
        if "quota" in error_str or "insufficient" in error_str or "balance" in error_str or "credit" in error_str:
            error_msg = f"""❌ Claude Quota Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Your Anthropic account has insufficient credits
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your billing at: https://console.anthropic.com/account/billing
2. Add payment method or purchase credits
3. Verify your usage limits

Error details: {str(e)}"""
        else:
            error_msg = f"""❌ Claude Rate Limit Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏱️ Too many requests sent to Anthropic
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Wait a few moments and try again
2. Implement request throttling
3. Check rate limits at: https://console.anthropic.com/account/limits

Current limits vary by plan (Free/Pro/Scale)

Error details: {str(e)}"""
        
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except APIConnectionError as e:
        error_msg = f"""❌ Claude Connection Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🌐 Unable to connect to Anthropic servers
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Check your internet connection
2. Verify Anthropic service status: https://status.anthropic.com
3. Check if you're behind a firewall/proxy
4. Try again in a few moments

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
    
    except APIStatusError as e:
        error_msg = f"""❌ Claude API Status Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ HTTP {e.status_code}: {e.message}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Status Code: {e.status_code}
Message: {e.message}

🔧 Check:
• API key validity
• Request parameters
• Service status: https://status.anthropic.com

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except APIError as e:
        error_msg = f"""❌ Claude API Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ Anthropic API service error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Error: {str(e)}

🔧 How to fix:
1. Check service status: https://status.anthropic.com
2. Verify your request parameters
3. Try again in a few moments"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except Exception as e:
        error_msg = f"❌ Claude {model} unexpected error: {str(e)}"
        logger.error(error_msg, exc_info=True)
        raise Exception(error_msg)
