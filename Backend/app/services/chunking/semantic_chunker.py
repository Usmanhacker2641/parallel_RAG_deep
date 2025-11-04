from typing import List
from loguru import logger

try:
    import nltk
    from sentence_transformers import SentenceTransformer
    import numpy as np
    DEPENDENCIES_AVAILABLE = True
    
    try:
        nltk.data.find('tokenizers/punkt')
    except LookupError:
        logger.info("Downloading NLTK punkt tokenizer")
        nltk.download('punkt', quiet=True)

    model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
except ImportError as e:
    logger.warning(f"Semantic chunker dependencies not available: {e}")
    DEPENDENCIES_AVAILABLE = False
    model = None

def chunk(text: str, similarity_threshold: float = 0.7) -> List[str]:
    if not DEPENDENCIES_AVAILABLE:
        logger.warning("Semantic chunker dependencies not available, using simple split")
        # Fallback to simple sentence splitting
        sentences = text.split('. ')
        return [s.strip() + '.' for s in sentences if s.strip()]
    
    logger.info(f"Semantic chunking with threshold={similarity_threshold}")
    logger.debug(f"Text length: {len(text)} characters")
    
    sentences = nltk.sent_tokenize(text)
    logger.debug(f"Split into {len(sentences)} sentences")
    
    if len(sentences) <= 1:
        return [text]
    
    embeddings = model.encode(sentences)
    logger.debug(f"Generated embeddings: shape={embeddings.shape}")
    
    chunks = []
    current_chunk = [sentences[0]]
    
    for i in range(1, len(sentences)):
        prev_emb = embeddings[i-1]
        curr_emb = embeddings[i]
        
        similarity = np.dot(prev_emb, curr_emb) / (np.linalg.norm(prev_emb) * np.linalg.norm(curr_emb))
        logger.debug(f"Sentence {i} similarity: {similarity:.4f}")
        
        if similarity >= similarity_threshold:
            current_chunk.append(sentences[i])
        else:
            chunks.append(" ".join(current_chunk))
            current_chunk = [sentences[i]]
    
    if current_chunk:
        chunks.append(" ".join(current_chunk))
    
    logger.info(f"Semantic chunking complete: {len(chunks)} chunks")
    return chunks
