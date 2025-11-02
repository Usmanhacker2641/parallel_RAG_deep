from loguru import logger

logger.info("=" * 60)
logger.info("Backend Import Test")
logger.info("=" * 60)

try:
    logger.info("Testing config...")
    from app.config import settings
    logger.success(f"✓ Config loaded: {settings.APP_NAME}")
    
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
    logger.success("✓ All pipeline steps imported")
    
    logger.info("Testing extractors...")
    from app.services.extractors import pdf_extractor, docx_extractor, ocr_service, asr_service
    logger.success("✓ All extractors imported")
    
    logger.info("Testing chunkers...")
    from app.services.chunking import fixed_chunker, semantic_chunker, dbscan_chunker
    logger.success("✓ All chunkers imported")
    
    logger.info("Testing embedders...")
    from app.services.embeddings import text_embedder
    logger.success("✓ Text embedder imported")
    
    logger.info("Testing vector DB...")
    from app.services.vector_db import FaissManager, MetadataStore
    logger.success("✓ FAISS manager and metadata store imported")
    
    logger.info("Testing LLM clients...")
    from app.services.llm import openai_client, gemini_client, claude_client
    logger.success("✓ All LLM clients imported")
    
    logger.info("Testing orchestrator...")
    from app.services.llm.orchestrator import LLMOrchestrator
    logger.success("✓ LLM orchestrator imported")
    
    logger.info("Testing API routers...")
    from app.api import ingestion, query, evaluation, config
    logger.success("✓ All API routers imported")
    
    logger.info("=" * 60)
    logger.success("✓ ALL IMPORTS SUCCESSFUL!")
    logger.info("=" * 60)
    
except Exception as e:
    logger.error("=" * 60)
    logger.error(f"✗ IMPORT TEST FAILED: {str(e)}")
    logger.error("=" * 60)
    import traceback
    traceback.print_exc()
