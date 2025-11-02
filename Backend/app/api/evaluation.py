from fastapi import APIRouter, UploadFile, File
from typing import Dict, Any
from loguru import logger

router = APIRouter()

@router.post("/upload-test-set")
async def upload_test_set(file: UploadFile = File(...)) -> Dict[str, Any]:
    logger.info(f"Received test set upload: {file.filename}")
    # TODO: Implement in Phase 2
    return {"message": "Test set upload - to be implemented"}

@router.post("/run-evaluation")
async def run_evaluation(test_set_id: str) -> Dict[str, Any]:
    logger.info(f"Starting evaluation for test set: {test_set_id}")
    # TODO: Implement in Phase 2
    return {"message": "Evaluation runner - to be implemented"}
