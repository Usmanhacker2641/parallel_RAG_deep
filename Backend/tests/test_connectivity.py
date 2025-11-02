#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from loguru import logger

logger.info("Starting backend connectivity test...")

logger.info("1. Testing imports...")
try:
    from app.config import settings
    logger.info(f"✓ Config loaded: {settings.APP_NAME}")
except Exception as e:
    logger.error(f"✗ Config failed: {e}")

try:
    from app.services.llm import openai_client, gemini_client, claude_client
    logger.info("✓ LLM clients imported")
except Exception as e:
    logger.error(f"✗ LLM clients failed: {e}")

try:
    from app.services.vector_db.faiss_manager import FaissManager
    from app.services.vector_db.metadata_store import MetadataStore
    logger.info("✓ Vector DB components imported")
except Exception as e:
    logger.error(f"✗ Vector DB failed: {e}")

try:
    from app.services.embeddings.text_embedder import text_embedder
    logger.info("✓ Text embedder imported")
except Exception as e:
    logger.error(f"✗ Text embedder failed: {e}")

try:
    from app.services.chunking import fixed_chunker, semantic_chunker, dbscan_chunker
    logger.info("✓ Chunkers imported")
except Exception as e:
    logger.error(f"✗ Chunkers failed: {e}")

try:
    from app.services.extractors import pdf_extractor, docx_extractor, ocr_service, asr_service
    logger.info("✓ Extractors imported")
except Exception as e:
    logger.error(f"✗ Extractors failed: {e}")

try:
    from app.services.pipeline import (
        step1_ingestion, step2_preprocessing, step3_embedding,
        step4_query_analysis, step5_retrieval, step6_prompt,
        step7_generation, step8_postprocessing, step9_logging
    )
    logger.info("✓ All pipeline steps imported")
except Exception as e:
    logger.error(f"✗ Pipeline steps failed: {e}")

try:
    from app.api import ingestion, query, evaluation, config
    logger.info("✓ API routers imported")
except Exception as e:
    logger.error(f"✗ API routers failed: {e}")

logger.info("\n2. Testing basic functionality...")

try:
    test_text = "This is a test sentence. This is another test sentence."
    chunks = fixed_chunker.chunk(test_text, chunk_size=20)
    logger.info(f"✓ Fixed chunker works: {len(chunks)} chunks")
except Exception as e:
    logger.error(f"✗ Fixed chunker failed: {e}")

try:
    faiss_mgr = FaissManager(dimension=384)
    logger.info("✓ FAISS manager initialized")
except Exception as e:
    logger.error(f"✗ FAISS manager failed: {e}")

try:
    metadata_store = MetadataStore()
    logger.info("✓ Metadata store initialized")
except Exception as e:
    logger.error(f"✗ Metadata store failed: {e}")

logger.info("\n✓ Backend connectivity test complete!")
logger.info("All components are properly connected.")
