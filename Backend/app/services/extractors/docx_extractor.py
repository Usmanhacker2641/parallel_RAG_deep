from docx import Document
from loguru import logger

async def extract(file_path: str) -> str:
    logger.info(f"Extracting text from DOCX: {file_path}")
    
    try:
        doc = Document(file_path)
        text = ""
        
        for para_num, paragraph in enumerate(doc.paragraphs):
            text += paragraph.text + "\n"
            logger.debug(f"Paragraph {para_num + 1}: {len(paragraph.text)} characters")
        
        logger.info(f"DOCX extraction complete: {len(text)} characters from {len(doc.paragraphs)} paragraphs")
        return text
        
    except Exception as e:
        logger.error(f"DOCX extraction failed: {str(e)}")
        raise
