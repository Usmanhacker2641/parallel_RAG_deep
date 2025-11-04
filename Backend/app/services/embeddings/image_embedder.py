import numpy as np
from loguru import logger
from PIL import Image

try:
    from transformers import CLIPProcessor, CLIPModel
    CLIP_AVAILABLE = True
except:
    CLIP_AVAILABLE = False
    logger.warning("CLIP not available for image embedding")

class ImageEmbedder:
    def __init__(self):
        logger.debug("Initializing ImageEmbedder")
        self.model = None
        self.processor = None
        self.model_loaded = False
        
    def _load_model(self):
        """Lazy load CLIP model only when needed"""
        if not self.model_loaded and CLIP_AVAILABLE:
            try:
                logger.info("Loading CLIP model for image embedding")
                self.model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
                self.processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
                logger.info("CLIP model loaded successfully")
            except Exception as e:
                logger.warning(f"Failed to load CLIP model: {e}")
                self.model = None
                self.processor = None
            self.model_loaded = True
    
    async def embed(self, image_path: str) -> np.ndarray:
        logger.info(f"Generating embedding for image: {image_path}")
        
        # Lazy load model on first use
        if not self.model_loaded:
            self._load_model()
        
        if self.model:
            try:
                image = Image.open(image_path)
                logger.debug(f"Image loaded: {image.size}")
                
                inputs = self.processor(images=image, return_tensors="pt")
                image_features = self.model.get_image_features(**inputs)
                
                embedding = image_features.detach().numpy()[0]
                logger.info(f"Image embedding generated: shape={embedding.shape}")
                
                return embedding
            except Exception as e:
                logger.error(f"Error generating image embedding: {e}")
                return self._fallback_embed(image_path)
        else:
            return self._fallback_embed(image_path)
    
    def _fallback_embed(self, image_path: str) -> np.ndarray:
        """Fallback embedding when CLIP is not available"""
        logger.warning("Using fallback image embedding")
        hash_val = hash(image_path)
        np.random.seed(abs(hash_val) % (2**32))
        embedding = np.random.randn(512).astype('float32')
        embedding = embedding / np.linalg.norm(embedding)
        return embedding

image_embedder = ImageEmbedder()
