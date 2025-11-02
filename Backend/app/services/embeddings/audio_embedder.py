import numpy as np
from loguru import logger
import whisper

logger.info("Loading Whisper model for audio embedding")
model = whisper.load_model("base")
logger.info("Whisper model loaded successfully")

class AudioEmbedder:
    def __init__(self):
        logger.debug("Initializing AudioEmbedder")
        self.model = model
    
    async def embed(self, audio_path: str) -> np.ndarray:
        logger.info(f"Generating embedding for audio: {audio_path}")
        
        try:
            audio = whisper.load_audio(audio_path)
            logger.debug(f"Audio loaded: {len(audio)} samples")
            
            audio = whisper.pad_or_trim(audio)
            mel = whisper.log_mel_spectrogram(audio).to(self.model.device)
            
            with whisper.DecodingOptions() as options:
                embedding = self.model.embed_audio(mel)
            
            embedding_array = embedding.detach().cpu().numpy()[0]
            logger.info(f"Audio embedding generated: shape={embedding_array.shape}")
            
            return embedding_array
            
        except Exception as e:
            logger.error(f"Audio embedding failed: {str(e)}")
            raise

audio_embedder = AudioEmbedder()
