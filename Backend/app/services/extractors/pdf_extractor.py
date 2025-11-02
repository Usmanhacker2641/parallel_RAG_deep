from PyPDF2 import PdfReader
from loguru import logger

async def extract(file_path: str) -> str:
    logger.info(f"Extracting text from PDF: {file_path}")
    
    try:
        reader = PdfReader(file_path)
        text = ""
        
        for page_num, page in enumerate(reader.pages):
            page_text = page.extract_text()
            text += page_text
            logger.debug(f"Page {page_num + 1}: {len(page_text)} characters")
        
        logger.info(f"PDF extraction complete: {len(text)} characters from {len(reader.pages)} pages")
        return text
        
    except Exception as e:
        logger.error(f"PDF extraction failed: {str(e)}")
        raise
