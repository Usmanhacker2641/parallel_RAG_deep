import faiss
import numpy as np
import os
from typing import Dict, Any, List
from loguru import logger
from app.config import settings

class FaissManager:
    def __init__(self, dimension: int = 384):
        logger.debug(f"Initializing FAISS manager with dimension: {dimension}")
        self.dimension = dimension
        self.index = None
        self.vector_id_counter = 0
        self.index_dir = settings.VECTOR_DB_PATH
        os.makedirs(self.index_dir, exist_ok=True)
        logger.info("FAISS manager initialized")
    
    def create_index(self):
        logger.info(f"Creating new FAISS index with dimension {self.dimension}")
        self.index = faiss.IndexFlatL2(self.dimension)
        logger.debug(f"Index created, total vectors: {self.index.ntotal}")
    
    def add_vectors(self, embeddings: List[np.ndarray]) -> List[int]:
        logger.info(f"Adding {len(embeddings)} vectors to index")
        
        if self.index is None:
            self.create_index()
        
        vectors = np.array(embeddings, dtype='float32')
        logger.debug(f"Vectors shape: {vectors.shape}")
        
        start_id = self.vector_id_counter
        self.index.add(vectors)
        
        vector_ids = list(range(start_id, start_id + len(embeddings)))
        self.vector_id_counter += len(embeddings)
        
        logger.info(f"Added vectors with IDs: {vector_ids[0]} to {vector_ids[-1]}")
        logger.debug(f"Total vectors in index: {self.index.ntotal}")
        
        return vector_ids
    
    def search(self, query_vector: np.ndarray, k: int = 5) -> Dict[str, Any]:
        logger.info(f"Searching for top {k} vectors")
        logger.debug(f"Query vector shape: {query_vector.shape}")
        
        if self.index is None or self.index.ntotal == 0:
            logger.warning("Index is empty, returning empty results")
            return {"indices": [], "distances": []}
        
        query_vector = query_vector.reshape(1, -1).astype('float32')
        
        distances, indices = self.index.search(query_vector, k)
        
        logger.info(f"Search complete: found {len(indices[0])} results")
        logger.debug(f"Distances: {distances[0]}")
        logger.debug(f"Indices: {indices[0]}")
        
        return {
            "indices": indices[0].tolist(),
            "distances": distances[0].tolist()
        }
    
    def save_index(self, document_id: str):
        logger.info(f"Saving index for document: {document_id}")
        
        if self.index is None:
            logger.warning("No index to save")
            return
        
        index_path = os.path.join(self.index_dir, f"{document_id}.index")
        faiss.write_index(self.index, index_path)
        
        logger.info(f"Index saved to {index_path}")
        logger.debug(f"Index contains {self.index.ntotal} vectors")
    
    def load_index(self, document_id: str):
        logger.info(f"Loading index for document: {document_id}")
        
        index_path = os.path.join(self.index_dir, f"{document_id}.index")
        
        if not os.path.exists(index_path):
            logger.warning(f"Index file not found: {index_path}")
            return False
        
        self.index = faiss.read_index(index_path)
        logger.info(f"Index loaded from {index_path}")
        logger.debug(f"Index contains {self.index.ntotal} vectors")
        
        return True
