from cryptography.fernet import Fernet
from typing import Optional
import os
import base64
from loguru import logger

class SecurityManager:
    def __init__(self):
        self.encryption_key = self._get_or_create_key()
        self.cipher = Fernet(self.encryption_key)
        logger.info("Security manager initialized")
    
    def _get_or_create_key(self) -> bytes:
        key_file = "data/.encryption_key"
        
        if os.path.exists(key_file):
            logger.debug("Loading existing encryption key")
            with open(key_file, "rb") as f:
                return f.read()
        else:
            logger.info("Generating new encryption key")
            key = Fernet.generate_key()
            os.makedirs("data", exist_ok=True)
            with open(key_file, "wb") as f:
                f.write(key)
            os.chmod(key_file, 0o600)
            return key
    
    def encrypt_api_key(self, api_key: str) -> str:
        logger.debug("Encrypting API key")
        encrypted = self.cipher.encrypt(api_key.encode())
        return base64.b64encode(encrypted).decode()
    
    def decrypt_api_key(self, encrypted_key: str) -> str:
        logger.debug("Decrypting API key")
        encrypted = base64.b64decode(encrypted_key.encode())
        decrypted = self.cipher.decrypt(encrypted)
        return decrypted.decode()
    
    def validate_api_key(self, api_key: Optional[str]) -> bool:
        if not api_key:
            logger.warning("API key is None or empty")
            return False
        
        if len(api_key) < 10:
            logger.warning("API key too short")
            return False
        
        return True
    
    def sanitize_input(self, text: str) -> str:
        logger.debug("Sanitizing input text")
        sanitized = text.strip()
        sanitized = sanitized.replace('\x00', '')
        return sanitized

security_manager = SecurityManager()

def encrypt_api_key(api_key: str) -> str:
    return security_manager.encrypt_api_key(api_key)

def decrypt_api_key(encrypted_key: str) -> str:
    return security_manager.decrypt_api_key(encrypted_key)

def validate_api_key(api_key: Optional[str]) -> bool:
    return security_manager.validate_api_key(api_key)

def sanitize_input(text: str) -> str:
    return security_manager.sanitize_input(text)
