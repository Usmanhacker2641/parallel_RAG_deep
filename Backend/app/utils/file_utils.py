import os
import hashlib
import time
from pathlib import Path
import aiofiles
from fastapi import UploadFile
from loguru import logger

async def save_upload_file(file: UploadFile, file_path: str) -> None:
    logger.info(f"Saving uploaded file to: {file_path}")
    
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    
    async with aiofiles.open(file_path, 'wb') as f:
        content = await file.read()
        await f.write(content)
    
    logger.debug(f"File saved successfully: {len(content)} bytes written")

def get_file_hash(file_path: str) -> str:
    logger.debug(f"Calculating hash for file: {file_path}")
    
    sha256_hash = hashlib.sha256()
    
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
    
    hash_value = sha256_hash.hexdigest()
    logger.debug(f"File hash: {hash_value}")
    return hash_value

def cleanup_old_files(directory: str, max_age_days: int = 30) -> int:
    logger.info(f"Cleaning up files older than {max_age_days} days in {directory}")
    
    if not os.path.exists(directory):
        logger.warning(f"Directory does not exist: {directory}")
        return 0
    
    current_time = time.time()
    max_age_seconds = max_age_days * 24 * 60 * 60
    deleted_count = 0
    
    for root, dirs, files in os.walk(directory):
        for filename in files:
            file_path = os.path.join(root, filename)
            file_age = current_time - os.path.getmtime(file_path)
            
            if file_age > max_age_seconds:
                try:
                    os.remove(file_path)
                    logger.debug(f"Deleted old file: {file_path}")
                    deleted_count += 1
                except Exception as e:
                    logger.error(f"Failed to delete {file_path}: {str(e)}")
    
    logger.info(f"Cleanup complete: {deleted_count} files deleted")
    return deleted_count
