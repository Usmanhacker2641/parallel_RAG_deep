import whisper
from loguru import logger

model = None

async def extract(file_path: str) -> str:
    global model
    logger.info(f"Extracting text from audio using ASR: {file_path}")
    
    try:
        if model is None:
            logger.info("Loading Whisper model (base)")
            model = whisper.load_model("base")
        
        logger.debug("Transcribing audio...")
        result = model.transcribe(file_path)
        text = result["text"]
        
        logger.info(f"ASR extraction complete: {len(text)} characters")
        logger.debug(f"Language detected: {result.get('language', 'unknown')}")
        
        return text
        
    except Exception as e:
        logger.error(f"ASR extraction failed: {str(e)}")
        raise
