import numpy as np
from loguru import logger
from PIL import Image
from transformers import CLIPProcessor, CLIPModel

logger.info("Loading CLIP model for image embedding")
model = CLIPModel.from_pretrained("openai/clip-vit-base-patch32")
processor = CLIPProcessor.from_pretrained("openai/clip-vit-base-patch32")
logger.info("CLIP model loaded successfully")

class ImageEmbedder:
    def __init__(self):
        logger.debug("Initializing ImageEmbedder")
        self.model = model
        self.processor = processor
    
    async def embed(self, image_path: str) -> np.ndarray:
        logger.info(f"Generating embedding for image: {image_path}")
        
        try:
            image = Image.open(image_path)
            logger.debug(f"Image loaded: {image.size}")
            
            inputs = self.processor(images=image, return_tensors="pt")
            image_features = self.model.get_image_features(**inputs)
            
            embedding = image_features.detach().numpy()[0]
            logger.info(f"Image embedding generated: shape={embedding.shape}")
            
            return embedding
            
        except Exception as e:
            logger.error(f"Image embedding failed: {str(e)}")
            raise

image_embedder = ImageEmbedder()
