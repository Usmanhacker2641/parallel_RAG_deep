from typing import Dict, Any
from loguru import logger
from app.services.embeddings.text_embedder import text_embedder
from app.utils.nlp_utils import clean_text

try:
    import spacy
    logger.info("Loading spaCy model: en_core_web_sm")
    nlp = spacy.load("en_core_web_sm")
    logger.info("spaCy model loaded successfully")
    SPACY_AVAILABLE = True
except:
    logger.warning("spaCy not available, using fallback NLP")
    SPACY_AVAILABLE = False
    nlp = None

async def analyze_query(query: str) -> Dict[str, Any]:
    logger.info(f"Step 4 - Starting query analysis for: {query}")
    logger.debug(f"Original query length: {len(query)} characters")
    
    # 1. Clean query
    logger.debug("Cleaning query text")
    cleaned_query = clean_text(query)
    logger.debug(f"Cleaned query: {cleaned_query}")
    
    # 2. NLP processing
    entities = []
    if SPACY_AVAILABLE:
        logger.debug("Applying spaCy NLP processing")
        doc = nlp(cleaned_query)
        
        # 3. Extract entities
        logger.debug("Extracting named entities")
        entities = [{"text": ent.text, "label": ent.label_} for ent in doc.ents]
        logger.info(f"Found {len(entities)} entities: {entities}")
    else:
        logger.debug("spaCy not available, skipping entity extraction")
    
    # 4. Detect question type
    logger.debug("Detecting question type")
    question_type = "general"
    if cleaned_query.lower().startswith(("what", "who", "where", "when", "why", "how")):
        question_type = cleaned_query.split()[0].lower()
    logger.info(f"Question type detected: {question_type}")
    
    # 5. Generate embedding
    logger.debug("Generating query embedding")
    query_embedding = await text_embedder.embed(cleaned_query)
    logger.debug(f"Query embedding shape: {query_embedding.shape}")
    
    result = {
        "original_query": query,
        "cleaned_query": cleaned_query,
        "entities": entities,
        "question_type": question_type,
        "query_embedding": query_embedding.tolist()
    }
    
    logger.info(f"Step 4 - Query analysis complete: {len(result['query_embedding'])} dimension embedding")
    return result

