from fastapi import UploadFile
from loguru import logger

ALLOWED_EXTENSIONS = {'.txt', '.pdf', '.docx', '.png', '.jpg', '.jpeg', '.wav', '.mp3', '.m4a'}
MAX_FILE_SIZE = 100 * 1024 * 1024  # 100MB

def validate_file_type(filename: str) -> bool:
    is_valid = any(filename.lower().endswith(ext) for ext in ALLOWED_EXTENSIONS)
    logger.debug(f"File type validation for {filename}: {is_valid}")
    return is_valid

def validate_file_size(file: UploadFile) -> bool:
    is_valid = file.size <= MAX_FILE_SIZE
    logger.debug(f"File size validation: {file.size} bytes, valid: {is_valid}")
    return is_valid
