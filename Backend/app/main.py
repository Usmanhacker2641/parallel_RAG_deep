from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from loguru import logger
from app.api import ingestion, query, evaluation, config, documents
from app.config import settings
from app.services.database import init_db

logger.info("Initializing RAG Multimodal System")

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application startup - Initializing database...")
    init_db()
    logger.info("Database initialized successfully")
    logger.info("Application startup complete")
    logger.info(f"Upload directory: {settings.UPLOAD_DIR}")
    logger.info(f"Vector DB path: {settings.VECTOR_DB_PATH}")
    logger.info(f"Metadata path: {settings.METADATA_PATH}")
    yield
    logger.info("Application shutting down")

app = FastAPI(title="RAG Multimodal System", version="1.0.0", lifespan=lifespan)

logger.info("Configuring CORS middleware")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger.info("Registering API routers")
app.include_router(ingestion.router, prefix="/api/v1/ingest", tags=["ingestion"])
app.include_router(query.router, prefix="/api/v1/query", tags=["query"])
app.include_router(evaluation.router, prefix="/api/v1/evaluate", tags=["evaluation"])
app.include_router(config.router, prefix="/api/v1/config", tags=["config"])
app.include_router(documents.router, prefix="/api/v1/documents", tags=["documents"])

@app.get("/api/v1/health")
async def health_check():
    logger.debug("Health check endpoint called")
    return {
        "status": "healthy",
        "app_name": settings.APP_NAME,
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting uvicorn server on 0.0.0.0:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)

