import numpy as np
from loguru import logger

try:
    import whisper
    WHISPER_AVAILABLE = True
except:
    WHISPER_AVAILABLE = False
    logger.warning("Whisper not available for audio embedding")

class AudioEmbedder:
    def __init__(self):
        logger.debug("Initializing AudioEmbedder")
        self.model = None
        self.model_loaded = False
        
    def _load_model(self):
        """Lazy load Whisper model only when needed"""
        if not self.model_loaded and WHISPER_AVAILABLE:
            try:
                logger.info("Loading Whisper model for audio embedding")
                self.model = whisper.load_model("base")
                logger.info("Whisper model loaded successfully")
            except Exception as e:
                logger.warning(f"Failed to load Whisper model: {e}")
                self.model = None
            self.model_loaded = True
    
    async def embed(self, audio_path: str) -> np.ndarray:
        logger.info(f"Generating embedding for audio: {audio_path}")
        
        # Lazy load model on first use
        if not self.model_loaded:
            self._load_model()
        
        if self.model:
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
                logger.error(f"Error generating audio embedding: {e}")
                return self._fallback_embed(audio_path)
        else:
            return self._fallback_embed(audio_path)
    
    def _fallback_embed(self, audio_path: str) -> np.ndarray:
        """Fallback embedding when Whisper is not available"""
        logger.warning("Using fallback audio embedding")
        hash_val = hash(audio_path)
        np.random.seed(abs(hash_val) % (2**32))
        embedding = np.random.randn(1280).astype('float32')
        embedding = embedding / np.linalg.norm(embedding)
        return embedding

audio_embedder = AudioEmbedder()
