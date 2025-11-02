import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from loguru import logger

logger.info("=" * 60)
logger.info("Backend Connectivity Test Starting")
logger.info("=" * 60)

try:
    logger.info("Testing config...")
    from app.config import settings
    logger.success(f"✓ Config loaded: {settings.APP_NAME}")
    
    logger.info("Testing API routers...")
    from app.api import ingestion, query, evaluation, config
    logger.success("✓ All API routers imported")
    
    logger.info("Testing pipeline steps...")
    from app.services.pipeline import (
        step1_ingestion,
        step2_preprocessing,
        step3_embedding,
        step4_query_analysis,
        step5_retrieval,
        step6_prompt,
        step7_generation,
        step8_postprocessing,
        step9_logging
    )
    logger.success("✓ All 9 pipeline steps imported")
    
    logger.info("Testing extractors...")
    from app.services.extractors import pdf_extractor, docx_extractor, ocr_service, asr_service
    logger.success("✓ All extractors imported")
    
    logger.info("Testing chunkers...")
    from app.services.chunking import fixed_chunker, semantic_chunker, dbscan_chunker
    logger.success("✓ All chunkers imported")
    
    logger.info("Testing embedders...")
    from app.services.embeddings import text_embedder, image_embedder, audio_embedder
    logger.success("✓ All embedders imported")
    
    logger.info("Testing vector DB...")
    from app.services.vector_db.faiss_manager import FaissManager
    from app.services.vector_db.metadata_store import MetadataStore
    logger.success("✓ Vector DB components imported")
    
    logger.info("Testing LLM clients...")
    from app.services.llm import openai_client, gemini_client, claude_client
    from app.services.llm.orchestrator import LLMOrchestrator
    logger.success("✓ All LLM clients imported")
    
    logger.info("Testing utilities...")
    from app.utils.validators import validate_file_type, validate_file_size
    from app.utils.file_utils import save_upload_file
    from app.utils.nlp_utils import clean_text
    logger.success("✓ All utilities imported")
    
    logger.info("=" * 60)
    logger.success("✓ ALL BACKEND COMPONENTS CONNECTED SUCCESSFULLY!")
    logger.info("=" * 60)
    
    logger.info("\nComponent Summary:")
    logger.info(f"  - API Endpoints: 4 (ingestion, query, evaluation, config)")
    logger.info(f"  - Pipeline Steps: 9 (steps 1-9)")
    logger.info(f"  - Extractors: 4 (PDF, DOCX, OCR, ASR)")
    logger.info(f"  - Chunkers: 3 (fixed, semantic, DBSCAN)")
    logger.info(f"  - Embedders: 3 (text, image, audio)")
    logger.info(f"  - LLM Clients: 3 (OpenAI, Gemini, Claude)")
    logger.info(f"  - Vector DB: FAISS + Metadata Store")
    logger.info(f"  - Utilities: validators, file_utils, nlp_utils")
    
    logger.info("\nNext Steps:")
    logger.info("  1. Set up .env file with API keys")
    logger.info("  2. Download spaCy model: python -m spacy download en_core_web_sm")
    logger.info("  3. Start server: uvicorn app.main:app --reload")
    
    sys.exit(0)
    
except Exception as e:
    logger.error("=" * 60)
    logger.error(f"✗ CONNECTIVITY TEST FAILED: {str(e)}")
    logger.error("=" * 60)
    import traceback
    traceback.print_exc()
    sys.exit(1)
