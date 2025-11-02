import pytesseract
from PIL import Image
from loguru import logger

async def extract(file_path: str) -> str:
    logger.info(f"Extracting text from image using OCR: {file_path}")
    
    try:
        image = Image.open(file_path)
        logger.debug(f"Image loaded: size={image.size}, mode={image.mode}")
        
        text = pytesseract.image_to_string(image)
        
        logger.info(f"OCR extraction complete: {len(text)} characters")
        return text
        
    except Exception as e:
        logger.error(f"OCR extraction failed: {str(e)}")
        raise
