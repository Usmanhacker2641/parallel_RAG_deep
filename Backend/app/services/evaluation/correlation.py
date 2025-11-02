from typing import List
import numpy as np
from loguru import logger

def calculate_pearson_correlation(x: List[float], y: List[float]) -> float:
    logger.debug(f"Calculating Pearson correlation for {len(x)} samples")
    
    if len(x) != len(y):
        logger.error(f"Array length mismatch: {len(x)} vs {len(y)}")
        raise ValueError("Arrays must have same length")
    
    if len(x) < 2:
        logger.warning("Insufficient samples for correlation")
        return 0.0
    
    x_arr = np.array(x)
    y_arr = np.array(y)
    
    correlation = np.corrcoef(x_arr, y_arr)[0, 1]
    
    if np.isnan(correlation):
        logger.warning("Correlation is NaN, returning 0.0")
        return 0.0
    
    logger.info(f"Pearson correlation: {correlation:.4f}")
    return float(correlation)

def calculate_spearman_correlation(x: List[float], y: List[float]) -> float:
    logger.debug(f"Calculating Spearman correlation for {len(x)} samples")
    
    if len(x) != len(y):
        logger.error(f"Array length mismatch: {len(x)} vs {len(y)}")
        raise ValueError("Arrays must have same length")
    
    if len(x) < 2:
        logger.warning("Insufficient samples for correlation")
        return 0.0
    
    def rank_data(data):
        sorted_indices = np.argsort(data)
        ranks = np.empty_like(sorted_indices)
        ranks[sorted_indices] = np.arange(len(data))
        return ranks
    
    x_ranks = rank_data(x)
    y_ranks = rank_data(y)
    
    correlation = calculate_pearson_correlation(x_ranks.tolist(), y_ranks.tolist())
    
    logger.info(f"Spearman correlation: {correlation:.4f}")
    return correlation

def calculate_kendall_tau(x: List[float], y: List[float]) -> float:
    logger.debug(f"Calculating Kendall's Tau for {len(x)} samples")
    
    if len(x) != len(y):
        logger.error(f"Array length mismatch: {len(x)} vs {len(y)}")
        raise ValueError("Arrays must have same length")
    
    n = len(x)
    if n < 2:
        logger.warning("Insufficient samples for correlation")
        return 0.0
    
    concordant = 0
    discordant = 0
    
    for i in range(n):
        for j in range(i + 1, n):
            x_diff = x[i] - x[j]
            y_diff = y[i] - y[j]
            
            if (x_diff > 0 and y_diff > 0) or (x_diff < 0 and y_diff < 0):
                concordant += 1
            elif (x_diff > 0 and y_diff < 0) or (x_diff < 0 and y_diff > 0):
                discordant += 1
    
    tau = (concordant - discordant) / (n * (n - 1) / 2)
    
    logger.info(f"Kendall's Tau: {tau:.4f}")
    return float(tau)
