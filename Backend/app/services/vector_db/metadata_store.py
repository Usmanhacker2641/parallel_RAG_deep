import json
import os
from typing import Dict, Any, Optional
from loguru import logger
from app.config import settings

class MetadataStore:
    def __init__(self):
        logger.debug("Initializing metadata store")
        self.metadata_dir = settings.METADATA_PATH
        os.makedirs(self.metadata_dir, exist_ok=True)
        self.metadata_cache = {}
        logger.info("Metadata store initialized")
    
    def save(self, document_id: str, chunk_id: str, metadata: Dict[str, Any]):
        logger.debug(f"Saving metadata for chunk: {chunk_id}")
        
        if document_id not in self.metadata_cache:
            self.metadata_cache[document_id] = {}
        
        self.metadata_cache[document_id][chunk_id] = metadata
        
        logger.debug(f"Metadata cached for {chunk_id}")
    
    def get_by_vector_id(self, vector_id: int) -> Optional[Dict[str, Any]]:
        logger.debug(f"Retrieving metadata for vector_id: {vector_id}")
        
        for document_id, chunks in self.metadata_cache.items():
            for chunk_id, metadata in chunks.items():
                if metadata.get("vector_id") == vector_id:
                    logger.debug(f"Found metadata for vector_id {vector_id}: {chunk_id}")
                    return metadata
        
        logger.warning(f"No metadata found for vector_id: {vector_id}")
        return None
    
    def get_by_chunk_id(self, chunk_id: str) -> Optional[Dict[str, Any]]:
        logger.debug(f"Retrieving metadata for chunk_id: {chunk_id}")
        
        for document_id, chunks in self.metadata_cache.items():
            if chunk_id in chunks:
                logger.debug(f"Found metadata for chunk_id: {chunk_id}")
                return chunks[chunk_id]
        
        logger.warning(f"No metadata found for chunk_id: {chunk_id}")
        return None
    
    def persist(self, document_id: str):
        logger.info(f"Persisting metadata for document: {document_id}")
        
        if document_id not in self.metadata_cache:
            logger.warning(f"No metadata to persist for document: {document_id}")
            return
        
        metadata_path = os.path.join(self.metadata_dir, f"{document_id}.json")
        
        with open(metadata_path, 'w') as f:
            json.dump(self.metadata_cache[document_id], f, indent=2)
        
        logger.info(f"Metadata persisted to {metadata_path}")
        logger.debug(f"Saved {len(self.metadata_cache[document_id])} chunks")
    
    def load(self, document_id: str) -> bool:
        logger.info(f"Loading metadata for document: {document_id}")
        
        metadata_path = os.path.join(self.metadata_dir, f"{document_id}.json")
        
        if not os.path.exists(metadata_path):
            logger.warning(f"Metadata file not found: {metadata_path}")
            return False
        
        with open(metadata_path, 'r') as f:
            self.metadata_cache[document_id] = json.load(f)
        
        logger.info(f"Metadata loaded from {metadata_path}")
        logger.debug(f"Loaded {len(self.metadata_cache[document_id])} chunks")
        
        return True
