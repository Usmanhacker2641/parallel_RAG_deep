import os
import uuid
from typing import Dict, Any
from fastapi import UploadFile, HTTPException
from loguru import logger
from app.config import settings
from app.utils.validators import validate_file_type, validate_file_size
from app.utils.file_utils import save_upload_file

async def ingest_file(file: UploadFile) -> Dict[str, Any]:
    logger.info(f"Step 1 - Starting file ingestion: {file.filename}")
    
    # 1. Validate file type
    if not validate_file_type(file.filename):
        logger.error(f"Unsupported file type: {file.filename}")
        raise HTTPException(400, "Unsupported file type")
    
    logger.debug(f"File type validated: {file.content_type}")
    
    # 2. Validate file size
    if not validate_file_size(file):
        logger.error(f"File too large: {file.filename}")
        raise HTTPException(400, "File too large (max 100MB)")
    
    logger.debug(f"File size validated: {file.size} bytes")
    
    # 3. Generate document ID
    document_id = str(uuid.uuid4())
    logger.info(f"Generated document ID: {document_id}")
    
    # 4. Save file
    file_path = os.path.join(settings.UPLOAD_DIR, f"{document_id}_{file.filename}")
    await save_upload_file(file, file_path)
    logger.info(f"File saved to: {file_path}")
    
    # 5. Return metadata
    metadata = {
        "document_id": document_id,
        "filename": file.filename,
        "file_path": file_path,
        "mime_type": file.content_type,
        "status": "uploaded"
    }
    logger.debug(f"Ingestion complete: {metadata}")
    return metadata

async def ingest_text(text: str) -> Dict[str, Any]:
    logger.info(f"Step 1 - Ingesting text: {len(text)} characters")
    
    document_id = str(uuid.uuid4())
    logger.info(f"Generated document ID: {document_id}")
    
    file_path = os.path.join(settings.UPLOAD_DIR, f"{document_id}.txt")
    
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(text)
    
    logger.info(f"Text saved to: {file_path}")
    
    metadata = {
        "document_id": document_id,
        "filename": f"{document_id}.txt",
        "file_path": file_path,
        "mime_type": "text/plain",
        "status": "uploaded"
    }
    logger.debug(f"Text ingestion complete: {metadata}")
    return metadata

async def ingest_url(url: str) -> Dict[str, Any]:
    logger.info(f"Step 1 - Ingesting URL: {url}")
    
    document_id = str(uuid.uuid4())
    logger.info(f"Generated document ID: {document_id}")
    
    metadata = {
        "document_id": document_id,
        "url": url,
        "status": "pending_download"
    }
    logger.debug(f"URL ingestion registered: {metadata}")
    return metadata

