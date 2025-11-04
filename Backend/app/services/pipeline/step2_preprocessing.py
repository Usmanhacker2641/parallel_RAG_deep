import re
from typing import List, Dict, Any
from loguru import logger
from app.utils.nlp_utils import clean_text

# Lazy imports for chunkers - will be loaded only when needed
fixed_chunker = None
semantic_chunker = None
dbscan_chunker = None

def get_chunker(strategy: str):
    """Lazy load chunkers only when needed"""
    global fixed_chunker, semantic_chunker, dbscan_chunker
    
    if strategy == "fixed" and fixed_chunker is None:
        try:
            from app.services.chunking import fixed_chunker as fc
            fixed_chunker = fc
        except:
            pass
    elif strategy == "semantic" and semantic_chunker is None:
        try:
            from app.services.chunking import semantic_chunker as sc
            semantic_chunker = sc
        except:
            pass
    elif strategy == "dbscan" and dbscan_chunker is None:
        try:
            from app.services.chunking import dbscan_chunker as dc
            dbscan_chunker = dc
        except:
            pass
    
    return {
        "fixed": fixed_chunker,
        "semantic": semantic_chunker,
        "dbscan": dbscan_chunker
    }.get(strategy)

async def preprocess_document(
    file_path: str, 
    file_type: str,
    chunking_strategy: str = "fixed",
    chunk_size: int = 500
) -> List[Dict[str, Any]]:
    logger.info(f"Step 2 - Starting preprocessing for: {file_path}")
    logger.debug(f"File type: {file_type}, Chunking strategy: {chunking_strategy}, Chunk size: {chunk_size}")
    
    # 1. Extract content by file type
    if file_type == "application/pdf":
        logger.info("Extracting content from PDF")
        from app.services.extractors import pdf_extractor
        raw_text = await pdf_extractor.extract(file_path)
    elif file_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
        logger.info("Extracting content from DOCX")
        from app.services.extractors import docx_extractor
        raw_text = await docx_extractor.extract(file_path)
    elif file_type.startswith("image/"):
        logger.info("Extracting content from image using OCR")
        from app.services.extractors import ocr_service
        raw_text = await ocr_service.extract(file_path)
    elif file_type.startswith("audio/"):
        logger.info("Extracting content from audio using ASR")
        from app.services.extractors import asr_service
        raw_text = await asr_service.extract(file_path)
    else:
        logger.info("Reading plain text file")
        with open(file_path, "r", encoding="utf-8") as f:
            raw_text = f.read()
    
    logger.debug(f"Extracted {len(raw_text)} characters")
    
    # 2. Clean text
    cleaned_text = clean_text(raw_text)
    logger.debug(f"Cleaned text: {len(cleaned_text)} characters")
    
    # 3. Apply chunking
    global fixed_chunker, semantic_chunker, dbscan_chunker
    
    if chunking_strategy == "fixed":
        logger.info(f"Applying fixed chunking with size {chunk_size}")
        if fixed_chunker is None:
            try:
                from app.services.chunking import fixed_chunker as fc
                fixed_chunker = fc
            except:
                pass
        if fixed_chunker:
            chunks = fixed_chunker.chunk(cleaned_text, chunk_size)
        else:
            # Simple fallback
            chunks = [cleaned_text[i:i+chunk_size] for i in range(0, len(cleaned_text), chunk_size)]
            
    elif chunking_strategy == "semantic":
        logger.info("Applying semantic chunking")
        if semantic_chunker is None:
            try:
                from app.services.chunking import semantic_chunker as sc
                semantic_chunker = sc
            except:
                pass
        if semantic_chunker:
            chunks = semantic_chunker.chunk(cleaned_text)
        else:
            logger.warning("Semantic chunker not available, using fixed chunking")
            chunks = [cleaned_text[i:i+chunk_size] for i in range(0, len(cleaned_text), chunk_size)]
            
    elif chunking_strategy == "dbscan":
        logger.info("Applying DBSCAN chunking")
        if dbscan_chunker is None:
            try:
                from app.services.chunking import dbscan_chunker as dc
                dbscan_chunker = dc
            except:
                pass
        if dbscan_chunker:
            chunks = dbscan_chunker.chunk(cleaned_text, epsilon=0.5, min_samples=2)
        else:
            logger.warning("DBSCAN chunker not available, using fixed chunking")
            chunks = [cleaned_text[i:i+chunk_size] for i in range(0, len(cleaned_text), chunk_size)]
    else:
        # Fallback to simple fixed chunking
        logger.warning(f"Unknown chunking strategy '{chunking_strategy}', using fixed chunking")
        chunks = [cleaned_text[i:i+chunk_size] for i in range(0, len(cleaned_text), chunk_size)]
    
    logger.info(f"Generated {len(chunks)} chunks")
    
    # 4. Add metadata
    chunks_with_metadata = []
    for idx, chunk_text in enumerate(chunks):
        chunks_with_metadata.append({
            "chunk_id": f"{file_path}_{idx}",
            "text": chunk_text,
            "position": idx,
            "source": file_path,
            "modality": "text"
        })
    
    logger.info(f"Step 2 - Preprocessing complete: {len(chunks_with_metadata)} chunks with metadata")
    logger.debug(f"First chunk preview: {chunks_with_metadata[0]['text'][:100] if chunks_with_metadata else 'No chunks'}")
    
    return chunks_with_metadata

async def preprocess(file_path: str, file_type: str, chunking_strategy: str = "fixed", chunk_size: int = 500) -> List[Dict[str, Any]]:
    return await preprocess_document(file_path, file_type, chunking_strategy, chunk_size)

async def preprocess_text(text: str, chunking_strategy: str = "fixed", chunk_size: int = 500) -> List[Dict[str, Any]]:
    logger.info(f"Step 2 - Starting text preprocessing: {len(text)} characters")
    logger.debug(f"Chunking strategy: {chunking_strategy}, Chunk size: {chunk_size}")
    
    import uuid
    text_id = str(uuid.uuid4())
    
    cleaned_text = clean_text(text)
    logger.debug(f"Cleaned text: {len(cleaned_text)} characters")
    
    if chunking_strategy == "fixed":
        logger.info(f"Applying fixed chunking with size {chunk_size}")
        chunks = fixed_chunker.chunk(cleaned_text, chunk_size)
    elif chunking_strategy == "semantic":
        logger.info("Applying semantic chunking")
        chunks = semantic_chunker.chunk(cleaned_text)
    elif chunking_strategy == "dbscan":
        logger.info("Applying DBSCAN chunking")
        chunks = dbscan_chunker.chunk(cleaned_text, epsilon=0.5, min_samples=2)
    else:
        chunks = [cleaned_text]
    
    logger.info(f"Generated {len(chunks)} chunks")
    
    chunks_with_metadata = []
    for idx, chunk_text in enumerate(chunks):
        chunks_with_metadata.append({
            "chunk_id": f"{text_id}_{idx}",
            "text": chunk_text,
            "position": idx,
            "source": "text_input",
            "modality": "text"
        })
    
    logger.info(f"Step 2 - Text preprocessing complete: {len(chunks_with_metadata)} chunks")
    return chunks_with_metadata


