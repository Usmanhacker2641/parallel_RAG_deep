from typing import List
from loguru import logger

def chunk(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    logger.info(f"Fixed chunking: size={chunk_size}, overlap={overlap}")
    logger.debug(f"Text length: {len(text)} characters")
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk_text = text[start:end]
        
        if chunk_text.strip():
            chunks.append(chunk_text)
            logger.debug(f"Chunk {len(chunks)}: start={start}, end={end}")
        
        start += (chunk_size - overlap)
    
    logger.info(f"Fixed chunking complete: {len(chunks)} chunks")
    return chunks
