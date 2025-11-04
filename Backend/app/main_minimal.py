from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from loguru import logger

logger.info("Initializing RAG Multimodal System (Minimal)")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup - Minimal version")
    logger.info("Upload directory: data/uploads")
    logger.info("Vector DB path: data/indexes")
    logger.info("Metadata path: data/metadata")
    yield
    logger.info("Application shutting down")

app = FastAPI(title="RAG Multimodal System (Minimal)", version="1.0.0", lifespan=lifespan)

logger.info("Configuring CORS middleware")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/v1/health")
async def health_check():
    logger.debug("Health check endpoint called")
    return {
        "status": "healthy",
        "app_name": "RAG Multimodal System (Minimal)",
        "version": "1.0.0",
        "note": "Running in minimal mode - advanced features disabled"
    }

@app.get("/")
async def root():
    return {"message": "RAG Multimodal System API", "status": "running"}

logger.info("Minimal FastAPI app initialized")