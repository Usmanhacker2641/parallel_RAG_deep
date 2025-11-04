try:
    from sklearn.cluster import DBSCAN
    from sklearn.feature_extraction.text import TfidfVectorizer
    import nltk
    DEPENDENCIES_AVAILABLE = True
except ImportError as e:
    DEPENDENCIES_AVAILABLE = False
    
from typing import List
from loguru import logger

def chunk(text: str, epsilon: float = 0.5, min_samples: int = 2) -> List[str]:
    if not DEPENDENCIES_AVAILABLE:
        logger.warning("DBSCAN chunker dependencies not available, using simple split")
        # Fallback to simple chunking
        sentences = text.split('. ')
        chunk_size = max(5, len(sentences) // 3)
        chunks = []
        current = []
        for i, s in enumerate(sentences):
            current.append(s)
            if len(current) >= chunk_size or i == len(sentences) - 1:
                chunks.append('. '.join(current) + '.')
                current = []
        return [c for c in chunks if c.strip()]
    
    logger.info(f"DBSCAN chunking started: epsilon={epsilon}, min_samples={min_samples}")
    logger.debug(f"Input text length: {len(text)} characters")
    
    # 1. Split into sentences
    nltk.download('punkt', quiet=True)
    sentences = nltk.sent_tokenize(text)
    logger.info(f"Text split into {len(sentences)} sentences")
    
    if len(sentences) < 2:
        logger.warning("Less than 2 sentences, returning original text")
        return [text]
    
    # 2. Vectorize sentences
    logger.info("Vectorizing sentences with TF-IDF")
    vectorizer = TfidfVectorizer(max_features=100)
    sentence_vectors = vectorizer.fit_transform(sentences).toarray()
    logger.debug(f"Sentence vectors shape: {sentence_vectors.shape}")
    
    # 3. Apply DBSCAN
    logger.info("Applying DBSCAN clustering")
    clustering = DBSCAN(eps=epsilon, min_samples=min_samples, metric='cosine')
    labels = clustering.fit_predict(sentence_vectors)
    logger.info(f"DBSCAN found {len(set(labels))} clusters (including noise)")
    logger.debug(f"Cluster labels: {labels}")
    
    # 4. Group by cluster
    chunks = []
    unique_labels = set(labels)
    logger.debug(f"Unique labels: {unique_labels}")
    
    for label in unique_labels:
        if label == -1:
            noise_count = sum(1 for l in labels if l == -1)
            logger.debug(f"Skipping {noise_count} noise sentences")
            continue
        
        cluster_sentences = [sentences[i] for i in range(len(sentences)) if labels[i] == label]
        chunk_text = " ".join(cluster_sentences)
        chunks.append(chunk_text)
        logger.debug(f"Cluster {label}: {len(cluster_sentences)} sentences, {len(chunk_text)} characters")
    
    logger.info(f"DBSCAN chunking complete: {len(chunks)} chunks created")
    return chunks
