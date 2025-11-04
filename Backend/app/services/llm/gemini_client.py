import os
import json
from loguru import logger
from app.config import settings

try:
    import google.generativeai as genai
    from google.api_core import exceptions as google_exceptions
    from app.services.llm.api_key_manager import api_key_manager
    GENAI_AVAILABLE = True
except ImportError:
    GENAI_AVAILABLE = False
    logger.warning("google.generativeai not available")

async def generate(model: str, prompt: str, **kwargs) -> str:
    logger.info(f"Gemini generate called for model: {model}")
    logger.debug(f"Prompt length: {len(prompt)} chars")
    
    if not GENAI_AVAILABLE:
        error_msg = "Google Generative AI library not available. Please install: pip install google-generativeai"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Get API key dynamically using centralized manager
    api_key = api_key_manager.get_key("gemini")
    if not api_key:
        provider_info = api_key_manager.get_provider_info("gemini")
        docs_url = provider_info.get("docs_url", "https://makersuite.google.com/app/apikey") if provider_info else "https://makersuite.google.com/app/apikey"
        error_msg = f"Gemini API key not configured. Please add your API key in Settings. Get a free key at: {docs_url}"
        logger.error(error_msg)
        raise Exception(error_msg)
    
    # Validate key format
    is_valid, validation_msg = api_key_manager.validate_key_format("gemini", api_key)
    if not is_valid:
        error_msg = f"Gemini API key format invalid: {validation_msg}"
        logger.warning(error_msg)
    
    # Configure with the API key
    genai.configure(api_key=api_key)
    logger.debug("Gemini configured with API key")
    
    # Handle model name - some models need "models/" prefix
    model_name = model
    if not model_name.startswith("models/"):
        # Check if it's a new model that needs the prefix
        new_models = [
            "gemini-2.5-pro", "gemini-2.5-flash", "gemini-2.0-flash", "gemini-2.0-pro",
            "gemini-flash-latest", "gemini-pro-latest", "gemma-3", "learnlm", "gemini-robotics"
        ]
        if any(model_name.startswith(nm) for nm in new_models):
            model_name = f"models/{model_name}"
            logger.debug(f"Added 'models/' prefix: {model_name}")
    
    # Default to gemini-2.0-flash if no specific model specified or old gemini-pro
    if model_name == "gemini-pro" or model_name == "models/gemini-pro":
        model_name = "models/gemini-2.0-flash"
        logger.info(f"Using default Gemini model: {model_name}")
    elif model_name == "gemini-2.0-flash":
        model_name = "models/gemini-2.0-flash"
        logger.debug(f"Using Gemini 2.0 Flash: {model_name}")
    
    try:
        logger.info(f"Sending request to Gemini {model_name}...")
        model_instance = genai.GenerativeModel(model_name)
        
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
        logger.info(f"✓ Gemini {model_name} response received: {len(result)} chars")
        logger.debug(f"Response preview: {result[:100]}...")
        
        # Log usage if available
        if hasattr(response, 'usage_metadata'):
            logger.info(f"Usage - Prompt tokens: {response.usage_metadata.prompt_token_count}, Response tokens: {response.usage_metadata.candidates_token_count}")
        
        return result
        
    except google_exceptions.PermissionDenied as e:
        error_msg = f"""❌ Gemini Authentication Failed
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
❌ Invalid API Key or Permission Denied
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your Gemini API key is invalid, expired, or you don't have permission.

🔧 How to fix:
1. Go to Settings → API Keys
2. Get a FREE API key from: https://makersuite.google.com/app/apikey
3. Update your Gemini API key
4. Ensure the API key has proper permissions

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except google_exceptions.ResourceExhausted as e:
        error_msg = f"""❌ Gemini Quota Exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 API quota or rate limit exceeded
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Wait a few moments and try again (rate limit)
2. Check your Google Cloud quotas
3. Enable billing if needed: https://console.cloud.google.com/billing
4. Monitor usage at: https://console.cloud.google.com/apis/

Free tier limits:
• 60 requests per minute
• Daily quotas apply

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except google_exceptions.InvalidArgument as e:
        error_msg = f"""❌ Gemini Invalid Request
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ Request parameters are invalid
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 Check:
• Model name is correct (gemini-2.0-flash)
• Temperature/top_p values are valid
• Max tokens within limits
• Prompt format is correct

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except google_exceptions.DeadlineExceeded as e:
        error_msg = f"""❌ Gemini Timeout
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⏱️ Request took too long to complete
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🔧 How to fix:
1. Try again with a shorter prompt
2. Check your internet connection
3. Reduce max_tokens if set too high

Error details: {str(e)}"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except google_exceptions.GoogleAPIError as e:
        error_msg = f"""❌ Gemini API Error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ Google API service error
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Error: {str(e)}

🔧 Check service status and try again"""
        logger.error(error_msg)
        raise Exception(error_msg)
        
    except AttributeError as e:
        if "text" in str(e):
            error_msg = f"""❌ Gemini Content Blocked
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🛡️ Response blocked by safety filters
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Your query or the generated response triggered safety filters.

🔧 How to fix:
1. Rephrase your query to be more specific
2. Avoid potentially sensitive topics
3. Try a different approach to your question

Error details: {str(e)}"""
            logger.error(error_msg)
            raise Exception(error_msg)
        else:
            error_msg = f"❌ Gemini Error: {str(e)}"
            logger.error(error_msg, exc_info=True)
            raise Exception(error_msg)
        
    except Exception as e:
        error_msg = f"❌ Gemini {model} unexpected error: {str(e)}"
        logger.error(error_msg, exc_info=True)
        raise Exception(error_msg)

        
        result = response.text
        logger.info(f"Gemini {model} response received: {len(result)} chars")
        return result
        
    except Exception as e:
        logger.error(f"Gemini {model} error: {str(e)}")
        raise
