# Backend Setup and Run Instructions

## Installation

1. Create virtual environment (recommended):
```bash
python -m venv venv
.\venv\Scripts\activate  # Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Download spaCy model:
```bash
python -m spacy download en_core_web_sm
```

4. Configure environment variables:
- Copy `.env` file and add your API keys
- OPENAI_API_KEY, GEMINI_API_KEY, ANTHROPIC_API_KEY

## Run Backend

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Test Connectivity

```bash
python tests/test_connectivity.py
```

## API Endpoints

- Health Check: GET http://localhost:8000/api/v1/health
- File Ingestion: POST http://localhost:8000/api/v1/ingest/file
- Text Ingestion: POST http://localhost:8000/api/v1/ingest/text
- Query: POST http://localhost:8000/api/v1/query/
- API Docs: http://localhost:8000/docs
