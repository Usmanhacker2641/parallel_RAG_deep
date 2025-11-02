from sentence_transformers import SentenceTransformer
import numpy as np
from loguru import logger

class TextEmbedder:
    def __init__(self):
        logger.info("Initializing TextEmbedder with sentence-transformers/all-MiniLM-L6-v2")
        self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
        logger.info("TextEmbedder initialized successfully")
    
    async def embed(self, text: str) -> np.ndarray:
        logger.debug(f"Embedding text: {len(text)} characters")
        embedding = self.model.encode(text, convert_to_numpy=True)
        logger.debug(f"Generated embedding with shape: {embedding.shape}")
        return embedding

text_embedder = TextEmbedder()
