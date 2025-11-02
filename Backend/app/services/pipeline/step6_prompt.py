from typing import List, Dict, Any
from loguru import logger

def construct_prompt(query: str, retrieved_chunks: List[Dict[str, Any]], max_tokens: int = 4000) -> str:
    logger.info(f"Step 6 - Constructing prompt with {len(retrieved_chunks)} chunks")
    logger.debug(f"Query: {query}")
    logger.debug(f"Max tokens limit: {max_tokens}")
    
    system_message = """You are a helpful AI assistant. Answer the question based on the provided context. 
If the context doesn't contain relevant information, say so clearly."""
    
    # 1. Format context
    logger.debug("Formatting retrieved chunks into context")
    context_parts = []
    for chunk in retrieved_chunks:
        context_parts.append(f"[Source {chunk['rank']}]: {chunk['text']}")
        logger.debug(f"Added chunk {chunk['chunk_id']} (rank {chunk['rank']}, score {chunk['score']:.4f})")
    
    context = "\n\n".join(context_parts)
    logger.debug(f"Context length before truncation: {len(context)} characters")
    
    # 2. Truncate if too long
    max_chars = max_tokens * 4
    if len(context) > max_chars:
        logger.warning(f"Context exceeds limit ({len(context)} > {max_chars}), truncating")
        context = context[:max_chars]
        logger.debug(f"Context truncated to {len(context)} characters")
    
    # 3. Build prompt
    logger.debug("Building final prompt")
    prompt = f"""{system_message}

Context:
{context}

Question: {query}

Answer:"""
    
    logger.info(f"Step 6 - Prompt construction complete: {len(prompt)} characters")
    return prompt

