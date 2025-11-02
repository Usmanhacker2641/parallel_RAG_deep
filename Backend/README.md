# Multimodal RAG System - Backend

## Overview
FastAPI-based backend for a multimodal Retrieval Augmented Generation (RAG) system with FAISS vector database, supporting text, PDF, DOCX, images, and audio files.

## Features
- **Multimodal Input Processing**: Text, PDF, DOCX, images (OCR), audio (ASR)
- **Advanced Chunking**: Fixed, semantic, and DBSCAN-based dynamic segmentation
- **Vector Search**: FAISS-powered similarity search with GPU support
- **Parallel LLM Generation**: Concurrent API calls to multiple LLMs (OpenAI, Google Gemini, Anthropic Claude)
- **Query Analysis**: NLP-based intent extraction and entity recognition
- **Evaluation Metrics**: Precision, recall, F1, MRR, NDCG
- **Comprehensive Logging**: Loguru-based logging throughout

## Tech Stack
- **Framework**: FastAPI 0.104.1
- **Vector DB**: FAISS (CPU/GPU)
- **Embeddings**: Sentence Transformers, CLIP, Whisper
- **NLP**: spaCy, NLTK
- **LLM APIs**: OpenAI, Google Generative AI, Anthropic
- **File Processing**: PyPDF2, python-docx, pytesseract, Whisper ASR
- **Database**: SQLAlchemy 2.0.23

## Installation

### Prerequisites
- Python 3.9-3.11
- Tesseract OCR (for image processing)
- FFmpeg (for audio processing)

### Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Download spaCy model**:
```bash
python -m spacy download en_core_web_sm
```

3. **Download NLTK data**:
```python
import nltk
nltk.download('punkt')
```

4. **Configure environment**:
Create `.env` file:
```
APP_NAME=RAG Multimodal System
DEBUG=False
CORS_ORIGINS=["http://localhost:3000"]

UPLOAD_DIR=data/uploads
VECTOR_DB_PATH=data/indexes
METADATA_PATH=data/metadata

EMBEDDING_DIM=384
DEFAULT_CHUNK_SIZE=500
DEFAULT_TOP_K=5
DEFAULT_TEMPERATURE=0.7

OPENAI_API_KEY=your_openai_key
GEMINI_API_KEY=your_gemini_key
ANTHROPIC_API_KEY=your_anthropic_key
```

5. **Create directories**:
```bash
mkdir -p data/uploads data/indexes data/metadata logs
```

## Running the Server

### Development
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production
```bash
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## API Endpoints

### Ingestion
- `POST /api/ingestion/upload` - Upload and process files
- `GET /api/ingestion/status/{document_id}` - Check processing status

### Query
- `POST /api/query/` - Execute RAG query with parallel LLM generation

### Evaluation
- `POST /api/evaluation/metrics` - Calculate retrieval metrics
- `POST /api/evaluation/feedback` - Submit user feedback

### Config
- `GET /api/config/models` - List available LLM models
- `POST /api/config/parameters` - Update runtime parameters

## Pipeline Architecture

### 9-Step Processing Pipeline

1. **Ingestion** - File upload, validation, storage
2. **Preprocessing** - Content extraction, cleaning, chunking
3. **Embedding** - Multi-modal embedding generation
4. **Query Analysis** - NLP processing, intent detection
5. **Retrieval** - FAISS k-NN search
6. **Prompt Construction** - Context formatting
7. **Parallel Generation** - Concurrent LLM API calls
8. **Postprocessing** - Response formatting, source mapping
9. **Logging** - Comprehensive metrics tracking

## Chunking Strategies

### Fixed Chunking
```python
# Character-based with overlap
chunk_size = 500
overlap = 50
```

### Semantic Chunking
```python
# Sentence embedding similarity
similarity_threshold = 0.7
```

### DBSCAN Chunking
```python
# Density-based clustering
epsilon = 0.5
min_samples = 2
```

## Supported File Types
- **Text**: .txt
- **Documents**: .pdf, .docx
- **Images**: .png, .jpg, .jpeg (OCR)
- **Audio**: .wav, .mp3, .m4a (ASR)

## LLM Integration

### Supported Models
- **OpenAI**: GPT-3.5, GPT-4, GPT-4 Turbo
- **Google**: Gemini Pro, Gemini Ultra
- **Anthropic**: Claude 3 Sonnet, Claude 3 Opus
- **Local**: Custom endpoints via configuration

### Generation Parameters
```python
{
    "temperature": 0.7,      # 0.0 - 2.0
    "top_p": 0.9,           # 0.0 - 1.0
    "frequency_penalty": 0.0,# -2.0 - 2.0
    "max_tokens": 512        # 1 - 4096
}
```

## Evaluation Metrics

- **Precision**: Relevant retrieved / Total retrieved
- **Recall**: Relevant retrieved / Total relevant
- **F1 Score**: Harmonic mean of precision and recall
- **MRR**: Mean Reciprocal Rank
- **NDCG**: Normalized Discounted Cumulative Gain

## Security

- API key encryption (AES-256)
- Input sanitization
- File validation (type, size)
- CORS configuration
- No API key logging

## Logging

Logs are stored in `logs/`:
- `app.log` - General application logs (INFO level)
- `error.log` - Error logs (ERROR level)

## Performance

- **Query Processing**: < 500ms (p95)
- **LLM Generation**: < 5s per model (p95)
- **End-to-End**: < 10s (p95)
- **Concurrent Queries**: 100
- **Max File Size**: 100MB

## Project Structure
```
backend/
├── app/
│   ├── api/              # API endpoints
│   ├── core/             # Core utilities (logging, security)
│   ├── models/           # Database models
│   ├── schemas/          # Pydantic schemas
│   ├── services/         # Business logic
│   │   ├── pipeline/     # 9-step RAG pipeline
│   │   ├── extractors/   # Content extractors
│   │   ├── chunking/     # Chunking strategies
│   │   ├── embeddings/   # Embedding models
│   │   ├── vector_db/    # FAISS manager
│   │   ├── llm/          # LLM clients
│   │   └── evaluation/   # Metrics calculation
│   ├── utils/            # Helper functions
│   ├── config.py         # Configuration
│   └── main.py           # FastAPI app
├── data/                 # Data storage
├── logs/                 # Log files
├── requirements.txt      # Dependencies
└── README.md            # This file
```

## Development

### Testing
```bash
pytest tests/
```

### Code Quality
```bash
# Format
black app/

# Lint
flake8 app/

# Type checking
mypy app/
```

## Troubleshooting

### Common Issues

1. **spaCy model not found**
   ```bash
   python -m spacy download en_core_web_sm
   ```

2. **FAISS import error**
   ```bash
   pip install faiss-cpu  # or faiss-gpu for GPU support
   ```

3. **Tesseract not found**
   - Install: `apt-get install tesseract-ocr` (Linux)
   - Or download from: https://github.com/tesseract-ocr/tesseract

4. **FFmpeg not found**
   - Install: `apt-get install ffmpeg` (Linux)
   - Or download from: https://ffmpeg.org/download.html

## License
MIT License

## Contributors
Development Team
