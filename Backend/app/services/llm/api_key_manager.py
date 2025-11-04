"""
Universal API Key Manager for any AI Model
Supports dynamic provider registration and validation
"""
import os
import json
from typing import Dict, Optional, List
from loguru import logger
from app.config import settings

class APIKeyManager:
    """Manage API keys for multiple AI providers"""
    
    # Provider configuration
    PROVIDERS = {
        "openai": {
            "name": "OpenAI",
            "env_var": "OPENAI_API_KEY",
            "models": ["gpt-4", "gpt-3.5-turbo", "gpt-4-turbo", "gpt-4o", "gpt-4o-mini"],
            "docs_url": "https://platform.openai.com/api-keys"
        },
        "gemini": {
            "name": "Google Gemini",
            "env_var": "GEMINI_API_KEY",
            "models": [
                # Gemini 2.5 Series
                "gemini-2.5-pro-preview-03-25",
                "gemini-2.5-flash-preview-05-20",
                "gemini-2.5-flash",
                "gemini-2.5-flash-lite-preview-06-17",
                "gemini-2.5-pro-preview-05-06",
                "gemini-2.5-pro-preview-06-05",
                "gemini-2.5-pro",
                "gemini-2.5-flash-lite",
                "gemini-2.5-flash-image-preview",
                "gemini-2.5-flash-image",
                "gemini-2.5-flash-preview-09-2025",
                "gemini-2.5-flash-lite-preview-09-2025",
                "gemini-2.5-flash-preview-tts",
                "gemini-2.5-pro-preview-tts",
                "gemini-2.5-computer-use-preview-10-2025",
                # Gemini 2.0 Series
                "gemini-2.0-flash-exp",
                "gemini-2.0-flash",
                "gemini-2.0-flash-001",
                "gemini-2.0-flash-exp-image-generation",
                "gemini-2.0-flash-lite-001",
                "gemini-2.0-flash-lite",
                "gemini-2.0-flash-preview-image-generation",
                "gemini-2.0-flash-lite-preview-02-05",
                "gemini-2.0-flash-lite-preview",
                "gemini-2.0-pro-exp",
                "gemini-2.0-pro-exp-02-05",
                "gemini-exp-1206",
                "gemini-2.0-flash-thinking-exp-01-21",
                "gemini-2.0-flash-thinking-exp",
                "gemini-2.0-flash-thinking-exp-1219",
                # Gemini Latest Aliases
                "gemini-flash-latest",
                "gemini-flash-lite-latest",
                "gemini-pro-latest",
                # Specialized Models
                "learnlm-2.0-flash-experimental",
                "gemini-robotics-er-1.5-preview",
                # Gemma Series
                "gemma-3-1b-it",
                "gemma-3-4b-it",
                "gemma-3-12b-it",
                "gemma-3-27b-it",
                "gemma-3n-e4b-it",
                "gemma-3n-e2b-it",
                # Legacy Models
                "gemini-pro",
                "gemini-pro-vision"
            ],
            "docs_url": "https://makersuite.google.com/app/apikey"
        },
        "anthropic": {
            "name": "Anthropic Claude",
            "env_var": "ANTHROPIC_API_KEY",
            "models": ["claude-3-sonnet", "claude-3-opus", "claude-3-haiku", "claude-3-5-sonnet"],
            "docs_url": "https://console.anthropic.com/account/keys"
        },
        "cohere": {
            "name": "Cohere",
            "env_var": "COHERE_API_KEY",
            "models": ["command", "command-light"],
            "docs_url": "https://dashboard.cohere.com/api-keys"
        },
        "huggingface": {
            "name": "Hugging Face",
            "env_var": "HUGGINGFACE_API_KEY",
            "models": ["any-hf-model"],
            "docs_url": "https://huggingface.co/settings/tokens"
        },
        "azure": {
            "name": "Azure OpenAI",
            "env_var": "AZURE_OPENAI_API_KEY",
            "models": ["azure-gpt-4", "azure-gpt-35-turbo"],
            "docs_url": "https://portal.azure.com"
        },
        "ollama": {
            "name": "Ollama (Local)",
            "env_var": "OLLAMA_BASE_URL",
            "models": [
                "phi4-mini",
                "llama2",
                "llama3",
                "mistral",
                "codellama",
                "neural-chat",
                "starling-lm",
                "dolphin-mistral",
                "phi",
                "orca-mini",
                "vicuna",
                "wizard-math",
                "wizardcoder"
            ],
            "docs_url": "https://ollama.ai",
            "is_local": True,
            "default_url": "http://localhost:11434"
        }
    }
    
    def __init__(self, api_keys_file: str = "data/api_keys.json"):
        self.api_keys_file = api_keys_file
        self._ensure_file_exists()
    
    def _ensure_file_exists(self):
        """Ensure the API keys file exists"""
        os.makedirs(os.path.dirname(self.api_keys_file), exist_ok=True)
        if not os.path.exists(self.api_keys_file):
            with open(self.api_keys_file, 'w') as f:
                json.dump({}, f)
    
    def get_key(self, provider: str) -> Optional[str]:
        """
        Get API key for a provider
        Checks: 1) Saved file, 2) Environment variable, 3) Settings
        """
        provider = provider.lower()
        
        # 1. Try loading from file
        try:
            with open(self.api_keys_file, 'r') as f:
                saved_keys = json.load(f)
                if provider in saved_keys and saved_keys[provider]:
                    logger.debug(f"Loaded {provider} API key from file")
                    return saved_keys[provider]
        except Exception as e:
            logger.warning(f"Could not load API keys from file: {e}")
        
        # 2. Try environment variable
        if provider in self.PROVIDERS:
            env_var = self.PROVIDERS[provider]["env_var"]
            env_key = os.getenv(env_var)
            if env_key and env_key not in ['', 'your_key_here', f'your_{provider}_key_here']:
                logger.debug(f"Loaded {provider} API key from environment")
                return env_key
        
        # 3. Try settings
        settings_key = getattr(settings, f"{provider.upper()}_API_KEY", None)
        if settings_key and settings_key not in ['', 'your_key_here', f'your_{provider}_key_here']:
            logger.debug(f"Loaded {provider} API key from settings")
            return settings_key
        
        logger.warning(f"No API key found for {provider}")
        return None
    
    def save_key(self, provider: str, api_key: str) -> bool:
        """Save API key for a provider"""
        provider = provider.lower()
        
        try:
            # Load existing keys
            keys = {}
            if os.path.exists(self.api_keys_file):
                with open(self.api_keys_file, 'r') as f:
                    keys = json.load(f)
            
            # Update with new key
            keys[provider] = api_key
            
            # Save to file
            with open(self.api_keys_file, 'w') as f:
                json.dump(keys, f, indent=2)
            
            logger.info(f"API key for {provider} saved successfully")
            
            # Also update environment variable
            if provider in self.PROVIDERS:
                env_var = self.PROVIDERS[provider]["env_var"]
                os.environ[env_var] = api_key
                logger.debug(f"Updated environment variable: {env_var}")
            
            return True
        except Exception as e:
            logger.error(f"Failed to save API key for {provider}: {e}")
            return False
    
    def delete_key(self, provider: str) -> bool:
        """Delete API key for a provider"""
        provider = provider.lower()
        
        try:
            if os.path.exists(self.api_keys_file):
                with open(self.api_keys_file, 'r') as f:
                    keys = json.load(f)
                
                if provider in keys:
                    del keys[provider]
                    
                    with open(self.api_keys_file, 'w') as f:
                        json.dump(keys, f, indent=2)
                    
                    logger.info(f"API key for {provider} deleted")
                    return True
            
            return False
        except Exception as e:
            logger.error(f"Failed to delete API key for {provider}: {e}")
            return False
    
    def list_configured(self) -> List[str]:
        """List all configured providers"""
        configured = []
        
        try:
            if os.path.exists(self.api_keys_file):
                with open(self.api_keys_file, 'r') as f:
                    keys = json.load(f)
                    configured = [p for p, k in keys.items() if k]
        except Exception as e:
            logger.error(f"Failed to list configured providers: {e}")
        
        return configured
    
    def get_all_keys_masked(self) -> Dict[str, str]:
        """Get all API keys with masking for security"""
        masked_keys = {}
        
        try:
            if os.path.exists(self.api_keys_file):
                with open(self.api_keys_file, 'r') as f:
                    keys = json.load(f)
                    
                    for provider, key in keys.items():
                        if key and len(key) > 8:
                            masked_keys[provider] = f"{key[:4]}...{key[-4:]}"
                        elif key:
                            masked_keys[provider] = "***"
        except Exception as e:
            logger.error(f"Failed to get masked keys: {e}")
        
        return masked_keys
    
    def add_custom_provider(self, provider: str, config: Dict):
        """Add a custom AI provider dynamically"""
        provider = provider.lower()
        self.PROVIDERS[provider] = {
            "name": config.get("name", provider.title()),
            "env_var": config.get("env_var", f"{provider.upper()}_API_KEY"),
            "models": config.get("models", []),
            "docs_url": config.get("docs_url", "")
        }
        logger.info(f"Added custom provider: {provider}")
    
    def get_provider_info(self, provider: str) -> Optional[Dict]:
        """Get information about a provider"""
        provider = provider.lower()
        return self.PROVIDERS.get(provider)
    
    def list_all_providers(self) -> List[Dict]:
        """List all available providers"""
        return [
            {
                "id": provider_id,
                **config
            }
            for provider_id, config in self.PROVIDERS.items()
        ]
    
    def validate_key_format(self, provider: str, api_key: str) -> tuple[bool, str]:
        """Validate API key format for common providers"""
        provider = provider.lower()
        
        if not api_key or len(api_key) < 10:
            return False, "API key is too short"
        
        # Provider-specific validation
        if provider == "openai":
            if not api_key.startswith("sk-"):
                return False, "OpenAI API keys should start with 'sk-'"
        
        elif provider == "anthropic":
            if not api_key.startswith("sk-ant-"):
                return False, "Anthropic API keys should start with 'sk-ant-'"
        
        elif provider == "gemini":
            if not api_key.startswith("AIza"):
                return False, "Gemini API keys should start with 'AIza'"
        
        return True, "Valid format"

# Global instance
api_key_manager = APIKeyManager()
