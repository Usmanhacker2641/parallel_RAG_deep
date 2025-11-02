from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from loguru import logger
import json
import os
from app.config import settings

router = APIRouter()

# File to store API keys
API_KEYS_FILE = os.path.join("data", "api_keys.json")

def load_api_keys() -> Dict[str, str]:
    """Load API keys from file"""
    if os.path.exists(API_KEYS_FILE):
        try:
            with open(API_KEYS_FILE, 'r') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Failed to load API keys: {e}")
    return {}

def save_api_keys(keys: Dict[str, str]) -> None:
    """Save API keys to file"""
    os.makedirs(os.path.dirname(API_KEYS_FILE), exist_ok=True)
    try:
        with open(API_KEYS_FILE, 'w') as f:
            json.dump(keys, f, indent=2)
        logger.info("API keys saved successfully")
    except Exception as e:
        logger.error(f"Failed to save API keys: {e}")
        raise

@router.get("/models")
async def get_models() -> Dict[str, List[str]]:
    logger.info("Fetching available models")
    return {"models": ["gpt-4", "gpt-3.5-turbo", "gemini-pro", "claude-3-sonnet"]}

@router.post("/api-keys")
async def save_api_key(provider: str, api_key: str) -> Dict[str, str]:
    logger.info(f"Saving API key for provider: {provider}")
    logger.debug(f"API key length: {len(api_key)}")
    
    try:
        # Load existing keys
        keys = load_api_keys()
        
        # Update with new key
        keys[provider] = api_key
        
        # Save to file
        save_api_keys(keys)
        
        # Also update environment variable
        env_var_map = {
            "openai": "OPENAI_API_KEY",
            "gemini": "GEMINI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY"
        }
        
        if provider.lower() in env_var_map:
            os.environ[env_var_map[provider.lower()]] = api_key
            logger.info(f"Updated environment variable: {env_var_map[provider.lower()]}")
        
        return {"status": "success", "message": f"API key for {provider} saved"}
    except Exception as e:
        logger.error(f"Failed to save API key: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/api-keys")
async def get_api_keys() -> Dict[str, Any]:
    """Get API keys status (masked for security)"""
    try:
        keys = load_api_keys()
        
        # Mask the keys for security
        masked_keys = {}
        for provider, key in keys.items():
            if key and len(key) > 8:
                masked_keys[provider] = f"{key[:4]}...{key[-4:]}"
            else:
                masked_keys[provider] = "***"
        
        return {
            "api_keys": masked_keys,
            "configured": list(keys.keys())
        }
    except Exception as e:
        logger.error(f"Failed to get API keys: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/api-keys/{provider}")
async def delete_api_key(provider: str) -> Dict[str, str]:
    """Delete an API key"""
    try:
        keys = load_api_keys()
        
        if provider in keys:
            del keys[provider]
            save_api_keys(keys)
            logger.info(f"Deleted API key for {provider}")
            return {"status": "success", "message": f"API key for {provider} deleted"}
        else:
            raise HTTPException(status_code=404, detail=f"No API key found for {provider}")
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to delete API key: {e}")
        raise HTTPException(status_code=500, detail=str(e))
