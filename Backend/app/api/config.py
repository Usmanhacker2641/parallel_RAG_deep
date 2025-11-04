from fastapi import APIRouter, HTTPException
from typing import Dict, Any, List
from pydantic import BaseModel
from loguru import logger
from app.services.llm.api_key_manager import api_key_manager

router = APIRouter()

class APIKeyRequest(BaseModel):
    provider: str
    api_key: str

class ProviderConfig(BaseModel):
    """Custom provider configuration"""
    name: str
    env_var: str = None
    models: List[str] = []
    docs_url: str = ""

@router.get("/models")
async def get_models() -> Dict[str, Any]:
    """Get available models for all providers"""
    logger.info("Fetching available models")
    
    all_models = []
    providers = api_key_manager.list_all_providers()
    
    for provider in providers:
        all_models.extend(provider.get("models", []))
    
    return {
        "models": all_models,
        "providers": providers
    }

@router.get("/providers")
async def get_providers() -> Dict[str, Any]:
    """Get all available providers and their details"""
    logger.info("Fetching provider information")
    
    providers = api_key_manager.list_all_providers()
    configured = api_key_manager.list_configured()
    
    return {
        "providers": providers,
        "configured": configured
    }

@router.post("/providers/custom")
async def add_custom_provider(provider_id: str, config: ProviderConfig) -> Dict[str, str]:
    """Add a custom AI provider"""
    logger.info(f"Adding custom provider: {provider_id}")
    
    try:
        api_key_manager.add_custom_provider(provider_id, {
            "name": config.name,
            "env_var": config.env_var or f"{provider_id.upper()}_API_KEY",
            "models": config.models,
            "docs_url": config.docs_url
        })
        
        return {"status": "success", "message": f"Custom provider {provider_id} added"}
    except Exception as e:
        logger.error(f"Failed to add custom provider: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/api-keys")
async def save_api_key(
    request: APIKeyRequest = None,
    provider: str = None,
    api_key: str = None
) -> Dict[str, Any]:
    """Save API key for a provider (accepts both request body and query params)"""
    
    # Support both request body and query params
    if request:
        provider_id = request.provider
        key = request.api_key
    elif provider and api_key:
        provider_id = provider
        key = api_key
    else:
        raise HTTPException(status_code=400, detail="Provider and API key required")
    
    # Map 'google' to 'gemini' for backwards compatibility
    if provider_id.lower() == 'google':
        provider_id = 'gemini'
        logger.debug(f"Mapped 'google' provider to 'gemini'")
    
    logger.info(f"Saving API key for provider: {provider_id}")
    logger.debug(f"API key length: {len(key)}")
    
    try:
        # Validate key format
        is_valid, validation_msg = api_key_manager.validate_key_format(provider_id, key)
        if not is_valid:
            logger.warning(f"API key validation warning: {validation_msg}")
        
        # Save the key
        success = api_key_manager.save_key(provider_id, key)
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to save API key")
        
        provider_info = api_key_manager.get_provider_info(provider_id)
        
        return {
            "status": "success",
            "message": f"API key for {provider_id} saved",
            "validation": {
                "is_valid": is_valid,
                "message": validation_msg
            },
            "provider": provider_info
        }
    except Exception as e:
        logger.error(f"Failed to save API key: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/api-keys")
async def get_api_keys() -> Dict[str, Any]:
    """Get API keys status (masked for security)"""
    try:
        masked_keys = api_key_manager.get_all_keys_masked()
        configured = api_key_manager.list_configured()
        
        return {
            "api_keys": masked_keys,
            "configured": configured,
            "providers": api_key_manager.list_all_providers()
        }
    except Exception as e:
        logger.error(f"Failed to get API keys: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/api-keys/{provider}")
async def delete_api_key(provider: str) -> Dict[str, str]:
    """Delete an API key"""
    logger.info(f"Deleting API key for provider: {provider}")
    
    try:
        success = api_key_manager.delete_key(provider)
        
        if not success:
            raise HTTPException(status_code=404, detail=f"API key for {provider} not found")
        
        return {"status": "success", "message": f"API key for {provider} deleted"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to delete API key: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/api-keys/{provider}/validate")
async def validate_api_key(provider: str) -> Dict[str, Any]:
    """Validate a provider's API key format and configuration"""
    logger.info(f"Validating API key for provider: {provider}")
    
    try:
        api_key = api_key_manager.get_key(provider)
        
        if not api_key:
            provider_info = api_key_manager.get_provider_info(provider)
            return {
                "configured": False,
                "message": f"No API key configured for {provider}",
                "provider_info": provider_info
            }
        
        is_valid, validation_msg = api_key_manager.validate_key_format(provider, api_key)
        
        return {
            "configured": True,
            "is_valid": is_valid,
            "message": validation_msg,
            "provider_info": api_key_manager.get_provider_info(provider),
            "masked_key": f"{api_key[:4]}...{api_key[-4:]}" if len(api_key) > 8 else "***"
        }
    except Exception as e:
        logger.error(f"Failed to validate API key: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/health")
async def health_check() -> Dict[str, Any]:
    """Health check endpoint with API key status"""
    logger.info("Health check requested")
    
    try:
        configured = api_key_manager.list_configured()
        all_providers = [p["id"] for p in api_key_manager.list_all_providers()]
        
        return {
            "status": "healthy",
            "configured_providers": configured,
            "available_providers": all_providers,
            "total_configured": len(configured)
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "degraded",
            "error": str(e)
        }
