from typing import List, Dict, Any
from loguru import logger
from app.services.embeddings import text_embedder, image_embedder, audio_embedder
from app.services.vector_db.faiss_manager import FaissManager
from app.services.vector_db.metadata_store import MetadataStore

async def embed_and_index(chunks: List[Dict[str, Any]], document_id: str) -> Dict[str, Any]:
    logger.info(f"Step 3 - Starting embedding and indexing for document: {document_id}")
    logger.info(f"Processing {len(chunks)} chunks")
    
    faiss_mgr = FaissManager()
    metadata_store = MetadataStore()
    
    embeddings = []
    metadata_list = []
    
    for idx, chunk in enumerate(chunks):
        modality = chunk.get("modality", "text")
        logger.debug(f"Processing chunk {idx + 1}/{len(chunks)}, modality: {modality}")
        
        # 1. Generate embedding by modality
        if modality == "text":
            logger.debug(f"Generating text embedding for chunk: {chunk['chunk_id']}")
            embedding = await text_embedder.embed(chunk["text"])
        elif modality == "image":
            logger.debug(f"Generating image embedding for: {chunk['file_path']}")
            embedding = await image_embedder.embed(chunk["file_path"])
        elif modality == "audio":
            logger.debug(f"Generating audio embedding for: {chunk['file_path']}")
            embedding = await audio_embedder.embed(chunk["file_path"])
        
        embeddings.append(embedding)
        metadata_list.append({
            "chunk_id": chunk["chunk_id"],
            "document_id": document_id,
            "text": chunk.get("text", ""),
            "position": chunk.get("position", 0),
            "source": chunk["source"],
            "modality": modality
        })
        
        logger.debug(f"Embedding generated: shape {embedding.shape if hasattr(embedding, 'shape') else len(embedding)}")
    
    logger.info(f"Generated {len(embeddings)} embeddings")
    
    # 2. Add to FAISS
    logger.info("Adding vectors to FAISS index")
    vector_ids = faiss_mgr.add_vectors(embeddings)
    logger.info(f"Added {len(vector_ids)} vectors to FAISS")
    
    # 3. Store metadata
    logger.info("Storing metadata")
    for vector_id, metadata in zip(vector_ids, metadata_list):
        metadata["vector_id"] = vector_id
        metadata_store.save(metadata)
        logger.debug(f"Saved metadata for vector_id: {vector_id}")
    
    logger.info(f"Stored {len(metadata_list)} metadata entries")
    
    # 4. Save index
    logger.info(f"Saving FAISS index for document: {document_id}")
    faiss_mgr.save_index(document_id)
    
    result = {
        "document_id": document_id,
        "chunks_indexed": len(chunks),
        "status": "indexed"
    }
    
    logger.info(f"Step 3 - Embedding and indexing complete: {result}")
    return result

