from typing import List
import numpy as np
from loguru import logger

def cosine_similarity(vec1: np.ndarray, vec2: np.ndarray) -> float:
    logger.debug(f"Calculating cosine similarity: shapes {vec1.shape}, {vec2.shape}")
    
    if vec1.shape != vec2.shape:
        logger.error(f"Shape mismatch: {vec1.shape} vs {vec2.shape}")
        raise ValueError("Vectors must have same shape")
    
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        logger.warning("Zero vector encountered, returning 0 similarity")
        return 0.0
    
    similarity = dot_product / (norm1 * norm2)
    
    logger.debug(f"Cosine similarity: {similarity:.4f}")
    return float(similarity)

def euclidean_distance(vec1: np.ndarray, vec2: np.ndarray) -> float:
    logger.debug(f"Calculating Euclidean distance: shapes {vec1.shape}, {vec2.shape}")
    
    if vec1.shape != vec2.shape:
        logger.error(f"Shape mismatch: {vec1.shape} vs {vec2.shape}")
        raise ValueError("Vectors must have same shape")
    
    distance = np.linalg.norm(vec1 - vec2)
    
    logger.debug(f"Euclidean distance: {distance:.4f}")
    return float(distance)

def manhattan_distance(vec1: np.ndarray, vec2: np.ndarray) -> float:
    logger.debug(f"Calculating Manhattan distance: shapes {vec1.shape}, {vec2.shape}")
    
    if vec1.shape != vec2.shape:
        logger.error(f"Shape mismatch: {vec1.shape} vs {vec2.shape}")
        raise ValueError("Vectors must have same shape")
    
    distance = np.sum(np.abs(vec1 - vec2))
    
    logger.debug(f"Manhattan distance: {distance:.4f}")
    return float(distance)

def jaccard_similarity(set1: set, set2: set) -> float:
    logger.debug(f"Calculating Jaccard similarity: {len(set1)} vs {len(set2)} items")
    
    if len(set1) == 0 and len(set2) == 0:
        logger.warning("Both sets are empty, returning 1.0")
        return 1.0
    
    intersection = len(set1.intersection(set2))
    union = len(set1.union(set2))
    
    if union == 0:
        logger.warning("Union is empty, returning 0.0")
        return 0.0
    
    similarity = intersection / union
    
    logger.debug(f"Jaccard similarity: {similarity:.4f} (intersection: {intersection}, union: {union})")
    return float(similarity)

def calculate_mrr(rankings: List[int]) -> float:
    logger.debug(f"Calculating MRR for {len(rankings)} queries")
    
    if len(rankings) == 0:
        logger.warning("No rankings provided, MRR is 0")
        return 0.0
    
    reciprocal_ranks = [1.0 / rank if rank > 0 else 0.0 for rank in rankings]
    mrr = sum(reciprocal_ranks) / len(rankings)
    
    logger.info(f"MRR: {mrr:.4f}")
    return mrr

def calculate_ndcg(relevance_scores: List[float], k: int = None) -> float:
    logger.debug(f"Calculating NDCG for {len(relevance_scores)} items")
    
    if len(relevance_scores) == 0:
        logger.warning("No relevance scores provided, NDCG is 0")
        return 0.0
    
    if k is None:
        k = len(relevance_scores)
    
    relevance_scores = relevance_scores[:k]
    
    dcg = sum([rel / np.log2(i + 2) for i, rel in enumerate(relevance_scores)])
    
    ideal_scores = sorted(relevance_scores, reverse=True)
    idcg = sum([rel / np.log2(i + 2) for i, rel in enumerate(ideal_scores)])
    
    if idcg == 0:
        logger.warning("IDCG is 0, returning 0")
        return 0.0
    
    ndcg = dcg / idcg
    
    logger.info(f"NDCG@{k}: {ndcg:.4f}")
    return float(ndcg)
