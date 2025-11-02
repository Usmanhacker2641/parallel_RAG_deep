# RAG Multimodal System - Quick Start Guide

## ✅ System Status: RUNNING

### Current Setup
- **Backend API**: Running on http://localhost:8000
- **Frontend UI**: Running on http://localhost:3000
- **API Documentation**: http://localhost:8000/docs

## How to Use the Application

### 1. Upload Documents
- Go to http://localhost:3000
- Click on "Upload Documents" or drag and drop files
- Supported formats:
  - Text files (.txt)
  - PDF documents (.pdf)
  - Word documents (.docx)
  - Images (.png, .jpg, .jpeg) - with OCR
  - Audio files (.wav, .mp3, .m4a) - with ASR

### 2. Configure Processing
Choose your chunking strategy:
- **Fixed Chunking**: Character-based with overlap (500 chars default)
- **Semantic Chunking**: Sentence similarity-based (0.7 threshold)
- **DBSCAN Chunking**: Density-based clustering (epsilon=0.5)

### 3. Query Your Data
- Type your question in the search box
- Select which LLM models to use (can select multiple):
  - OpenAI GPT models
  - Google Gemini
  - Anthropic Claude
- Adjust parameters:
  - Top-K: Number of chunks to retrieve (1-20)
  - Temperature: Response creativity (0-2)
  - Max Tokens: Response length (1-4096)

### 4. View Results
- See responses from all selected models side-by-side
- Review retrieved document chunks with relevance scores
- Provide feedback on response quality

## API Endpoints

### Ingestion
- `POST /api/v1/ingest/upload` - Upload files
- `GET /api/v1/ingest/status/{id}` - Check processing status

### Query
- `POST /api/v1/query/` - Execute RAG query

### Evaluation
- `POST /api/v1/evaluate/metrics` - Calculate metrics
- `POST /api/v1/evaluate/feedback` - Submit feedback

### Configuration
- `GET /api/v1/config/models` - List available models
- `POST /api/v1/config/parameters` - Update settings

## Important Notes

### API Keys Required
Before using LLM features, update your API keys in:
`C:\Users\Dell\Downloads\parallel_RAG_deep\Backend\.env`

```
OPENAI_API_KEY=your_actual_openai_key
GEMINI_API_KEY=your_actual_gemini_key
ANTHROPIC_API_KEY=your_actual_anthropic_key
```

### Data Storage
- Uploaded files: `Backend/data/uploads/`
- Vector indexes: `Backend/data/indexes/`
- Metadata: `Backend/data/metadata/`
- Logs: `Backend/logs/`

## Stopping the Servers

### To stop the backend:
Close the PowerShell window running the backend server

### To stop the frontend:
Close the PowerShell window running the frontend server

## Restarting the System

### Option 1: Using Batch Files
Double-click these files in the project root:
- `start_backend.bat` - Starts the backend
- `start_frontend.bat` - Starts the frontend

### Option 2: Manual Start

**Backend:**
```powershell
cd C:\Users\Dell\Downloads\parallel_RAG_deep\Backend
python run_server.py
```

**Frontend:**
```powershell
cd C:\Users\Dell\Downloads\parallel_RAG_deep\frontend
npm run dev
```

## Features Implemented

✅ **Multimodal Input Processing**
- Text, PDF, DOCX extraction
- OCR for images (Tesseract)
- ASR for audio (Whisper)

✅ **Advanced Chunking**
- Fixed size with overlap
- Semantic similarity-based
- DBSCAN clustering

✅ **Vector Search**
- FAISS similarity search
- Metadata filtering
- Top-K retrieval

✅ **Parallel LLM Generation**
- Concurrent API calls
- Multiple model comparison
- Configurable parameters

✅ **Query Analysis**
- NLP-based intent detection
- Entity extraction
- Query expansion

✅ **Evaluation Metrics**
- Precision, Recall, F1
- MRR, NDCG
- User feedback tracking

✅ **Comprehensive Logging**
- Request/response tracking
- Performance metrics
- Error monitoring

## Troubleshooting

### Backend won't start
1. Check if port 8000 is already in use
2. Verify all dependencies are installed
3. Check logs in `Backend/logs/error.log`

### Frontend won't start
1. Ensure node_modules are installed: `npm install`
2. Check if port 3000 is available
3. Verify `.env.local` file exists

### API connection errors
1. Verify backend is running on port 8000
2. Check CORS settings in `Backend/app/main.py`
3. Ensure `.env.local` has correct API URL

### LLM not responding
1. Verify API keys are set in `.env`
2. Check API key validity
3. Review rate limits for each provider

## Performance Tips

1. **Faster Processing**: Use Fixed chunking for speed
2. **Better Quality**: Use Semantic chunking for accuracy
3. **Multiple Models**: Query 2-3 models for comparison
4. **Optimal Top-K**: Use 5-10 for best results
5. **Lower Temperature**: Use 0.3-0.7 for factual responses

## Next Steps

1. ✅ Configure your API keys in `.env`
2. ✅ Upload your first document
3. ✅ Try querying with different models
4. ✅ Experiment with chunking strategies
5. ✅ Review evaluation metrics
6. ✅ Provide feedback to improve results

## Support

For issues or questions:
- Check API documentation: http://localhost:8000/docs
- Review logs in `Backend/logs/`
- Check error messages in the console

---

**System Version**: 1.0.0  
**Last Updated**: November 1, 2025
