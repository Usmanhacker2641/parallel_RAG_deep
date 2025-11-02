import re
from typing import List
from collections import Counter
from loguru import logger

def clean_text(text: str) -> str:
    logger.debug(f"Cleaning text: {len(text)} characters")
    
    # Remove extra whitespace
    text = re.sub(r'\s+', ' ', text)
    
    # Remove special characters but keep punctuation
    text = re.sub(r'[^\w\s\.,!?;:()\-\'"]+', '', text)
    
    # Normalize line breaks
    text = re.sub(r'\n+', '\n', text)
    
    # Strip leading/trailing whitespace
    text = text.strip()
    
    logger.debug(f"Cleaned text: {len(text)} characters")
    return text

def extract_keywords(text: str, top_n: int = 10) -> List[str]:
    logger.debug(f"Extracting top {top_n} keywords from text")
    
    # Simple keyword extraction using word frequency
    # Remove common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
        'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
        'would', 'should', 'could', 'may', 'might', 'can', 'this', 'that',
        'these', 'those', 'it', 'its', 'they', 'them', 'their'
    }
    
    # Tokenize and clean
    words = re.findall(r'\b[a-z]{3,}\b', text.lower())
    
    # Filter stop words and count
    filtered_words = [w for w in words if w not in stop_words]
    word_counts = Counter(filtered_words)
    
    # Get top N keywords
    keywords = [word for word, count in word_counts.most_common(top_n)]
    
    logger.debug(f"Extracted keywords: {keywords}")
    return keywords

def detect_language(text: str) -> str:
    logger.debug("Detecting language from text")
    
    # Simple heuristic-based language detection
    # Check for common language patterns
    
    # English indicators
    english_words = ['the', 'is', 'and', 'to', 'of', 'in', 'a', 'that']
    english_count = sum(1 for word in english_words if word in text.lower())
    
    if english_count >= 3:
        logger.debug("Detected language: English")
        return "en"
    
    # Default to English
    logger.debug("Defaulting to English")
    return "en"
