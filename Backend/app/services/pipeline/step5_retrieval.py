from typing import Dict, Any, List
import numpy as np
from loguru import logger
from app.services.vector_db.faiss_manager import FaissManager
from app.services.vector_db.metadata_store import MetadataStore

async def retrieve(query_embedding: list, top_k: int = 5) -> List[Dict[str, Any]]:
    logger.info(f"Step 5 - Starting retrieval for top {top_k} chunks")
    logger.debug(f"Query embedding length: {len(query_embedding)}")
    
    faiss_mgr = FaissManager()
    metadata_store = MetadataStore()
    logger.debug("Initialized FAISS manager and metadata store")
    
    # 1. Convert to numpy array
    logger.debug("Converting query embedding to numpy array")
    query_vector = np.array(query_embedding, dtype='float32')
    logger.debug(f"Query vector shape: {query_vector.shape}")
    
    # 2. Search FAISS
    logger.info(f"Searching FAISS index for {top_k} nearest neighbors")
    search_results = faiss_mgr.search(query_vector, k=top_k)
    logger.debug(f"Search results: {len(search_results['indices'])} indices found")
    
    # 3. Retrieve metadata
    logger.debug("Retrieving metadata for matched vectors")
    retrieved_chunks = []
    for idx, (vector_id, distance) in enumerate(
        zip(search_results["indices"], search_results["distances"])
    ):
        logger.debug(f"Processing result {idx+1}: vector_id={vector_id}, distance={distance}")
        metadata = metadata_store.get_by_vector_id(vector_id)
        if metadata:
            similarity_score = float(1 / (1 + distance))
            retrieved_chunks.append({
                "rank": idx + 1,
                "chunk_id": metadata["chunk_id"],
                "text": metadata["text"],
                "source": metadata["source"],
                "modality": metadata["modality"],
                "score": similarity_score
            })
            logger.debug(f"Added chunk {metadata['chunk_id']} with score {similarity_score:.4f}")
        else:
            logger.warning(f"No metadata found for vector_id {vector_id}")
    
    logger.info(f"Step 5 - Retrieval complete: {len(retrieved_chunks)} chunks retrieved")
    return retrieved_chunks
