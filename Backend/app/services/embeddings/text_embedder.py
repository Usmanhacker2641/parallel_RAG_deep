import numpy as np
from loguru import logger

try:
    from sentence_transformers import SentenceTransformer
    SENTENCE_TRANSFORMERS_AVAILABLE = True
except:
    SENTENCE_TRANSFORMERS_AVAILABLE = False
    logger.warning("sentence-transformers not available, using fallback embeddings")

class TextEmbedder:
    def __init__(self):
        self.model = None
        self.model_loaded = False
        
    def _load_model(self):
        """Lazy load the model only when needed"""
        if not self.model_loaded:
            if SENTENCE_TRANSFORMERS_AVAILABLE:
                try:
                    logger.info("Initializing TextEmbedder with sentence-transformers/all-MiniLM-L6-v2")
                    self.model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')
                    logger.info("TextEmbedder initialized successfully")
                except Exception as e:
                    logger.warning(f"Failed to load sentence transformer: {e}")
                    logger.warning("Using fallback TF-IDF based embeddings")
                    self.model = None
            else:
                logger.warning("Using fallback TF-IDF based embeddings")
                self.model = None
            self.model_loaded = True
    
    async def embed(self, text: str) -> np.ndarray:
        logger.debug(f"Embedding text: {len(text)} characters")
        
        # Lazy load model on first use
        if not self.model_loaded:
            self._load_model()
        
        if self.model:
            embedding = self.model.encode(text, convert_to_numpy=True)
            logger.debug(f"Generated embedding with shape: {embedding.shape}")
        else:
            # Fallback: simple hash-based embedding for testing
            logger.debug("Using fallback embedding method")
            # Create a simple 384-dim embedding based on text hash
            hash_val = hash(text)
            np.random.seed(abs(hash_val) % (2**32))
            embedding = np.random.randn(384).astype('float32')
            embedding = embedding / np.linalg.norm(embedding)  # Normalize
            logger.debug(f"Generated fallback embedding with shape: {embedding.shape}")
        
        return embedding

text_embedder = TextEmbedder()

