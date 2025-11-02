from typing import List, Set
from loguru import logger

def calculate_precision(retrieved: Set[str], relevant: Set[str]) -> float:
    logger.debug(f"Calculating precision: {len(retrieved)} retrieved, {len(relevant)} relevant")
    
    if len(retrieved) == 0:
        logger.warning("No retrieved items, precision is 0")
        return 0.0
    
    true_positives = len(retrieved.intersection(relevant))
    precision = true_positives / len(retrieved)
    
    logger.info(f"Precision: {precision:.4f} (TP: {true_positives})")
    return precision

def calculate_recall(retrieved: Set[str], relevant: Set[str]) -> float:
    logger.debug(f"Calculating recall: {len(retrieved)} retrieved, {len(relevant)} relevant")
    
    if len(relevant) == 0:
        logger.warning("No relevant items, recall is 0")
        return 0.0
    
    true_positives = len(retrieved.intersection(relevant))
    recall = true_positives / len(relevant)
    
    logger.info(f"Recall: {recall:.4f} (TP: {true_positives})")
    return recall

def calculate_f1(precision: float, recall: float) -> float:
    logger.debug(f"Calculating F1 score: P={precision:.4f}, R={recall:.4f}")
    
    if precision + recall == 0:
        logger.warning("Precision and recall are both 0, F1 is 0")
        return 0.0
    
    f1 = 2 * (precision * recall) / (precision + recall)
    
    logger.info(f"F1 Score: {f1:.4f}")
    return f1

def calculate_f1_from_sets(retrieved: Set[str], relevant: Set[str]) -> dict:
    logger.info("Calculating precision, recall, and F1 score")
    
    precision = calculate_precision(retrieved, relevant)
    recall = calculate_recall(retrieved, relevant)
    f1 = calculate_f1(precision, recall)
    
    true_positives = len(retrieved.intersection(relevant))
    false_positives = len(retrieved - relevant)
    false_negatives = len(relevant - retrieved)
    
    result = {
        "precision": precision,
        "recall": recall,
        "f1_score": f1,
        "true_positives": true_positives,
        "false_positives": false_positives,
        "false_negatives": false_negatives
    }
    
    logger.debug(f"Metrics: {result}")
    return result

def calculate_average_precision(retrieved: List[str], relevant: Set[str]) -> float:
    logger.debug(f"Calculating average precision for {len(retrieved)} retrieved items")
    
    if len(relevant) == 0:
        logger.warning("No relevant items, AP is 0")
        return 0.0
    
    precision_sum = 0.0
    relevant_count = 0
    
    for i, item in enumerate(retrieved):
        if item in relevant:
            relevant_count += 1
            precision_at_i = relevant_count / (i + 1)
            precision_sum += precision_at_i
            logger.debug(f"Relevant item at position {i+1}, P@{i+1}: {precision_at_i:.4f}")
    
    if relevant_count == 0:
        logger.warning("No relevant items found in retrieved set, AP is 0")
        return 0.0
    
    average_precision = precision_sum / len(relevant)
    
    logger.info(f"Average Precision: {average_precision:.4f}")
    return average_precision
