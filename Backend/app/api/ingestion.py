from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from typing import Dict, Any
from loguru import logger
from sqlalchemy.orm import Session
from datetime import datetime
from app.services.pipeline import step1_ingestion, step2_preprocessing, step3_embedding
from app.services.database import get_db_session
from app.models.document import Document, Chunk
import os

router = APIRouter()

@router.post("/file")
async def ingest_file(file: UploadFile = File(...), db: Session = Depends(get_db_session)) -> Dict[str, Any]:
    logger.info(f"Received file ingestion request: {file.filename}")
    
    try:
        logger.info("Starting Step 1: Ingestion")
        ingestion_result = await step1_ingestion.ingest_file(file)
        
        # Save document to database
        document = Document(
            id=ingestion_result["document_id"],
            filename=ingestion_result["filename"],
            file_path=ingestion_result["file_path"],
            mime_type=ingestion_result["mime_type"],
            file_size=file.size if hasattr(file, 'size') else os.path.getsize(ingestion_result["file_path"]),
            status="processing",
            uploaded_at=datetime.utcnow()
        )
        db.add(document)
        db.commit()
        logger.info(f"Document saved to database: {document.id}")
        
        logger.info("Starting Step 2: Preprocessing")
        preprocessing_result = await step2_preprocessing.preprocess(
            file_path=ingestion_result["file_path"],
            file_type=ingestion_result["mime_type"],
            chunking_strategy="dbscan"
        )
        
        logger.info("Starting Step 3: Embedding")
        embedding_result = await step3_embedding.embed_and_index(
            chunks=preprocessing_result,
            document_id=ingestion_result["document_id"]
        )
        
        # Save chunks to database
        for idx, chunk_data in enumerate(preprocessing_result):
            chunk = Chunk(
                id=f"{ingestion_result['document_id']}_chunk_{idx}",
                document_id=ingestion_result["document_id"],
                chunk_index=idx,
                text=chunk_data.get("text", ""),
                modality=chunk_data.get("modality", "text"),
                source=chunk_data.get("source", ""),
                created_at=datetime.utcnow()
            )
            db.add(chunk)
        
        # Update document status
        document.status = "completed"
        document.processed_at = datetime.utcnow()
        db.commit()
        logger.info(f"Saved {len(preprocessing_result)} chunks to database")
        
        result = {
            "status": "success",
            "document_id": ingestion_result["document_id"],
            "filename": ingestion_result["filename"],
            "chunks_processed": embedding_result["chunks_indexed"],
            "message": "File ingested and indexed successfully"
        }
        
        logger.info(f"File ingestion complete: {result}")
        return result
        
    except Exception as e:
        logger.error(f"File ingestion failed: {str(e)}")
        # Update document status to error if it was created
        try:
            if 'ingestion_result' in locals():
                doc = db.query(Document).filter(Document.id == ingestion_result["document_id"]).first()
                if doc:
                    doc.status = "error"
                    doc.error_message = str(e)
                    db.commit()
        except:
            pass
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/text")
async def ingest_text(text: str, db: Session = Depends(get_db_session)) -> Dict[str, Any]:
    logger.info(f"Received text ingestion request: {len(text)} characters")
    
    try:
        import uuid
        document_id = str(uuid.uuid4())
        
        # Save document to database
        document = Document(
            id=document_id,
            filename=f"text_{document_id[:8]}.txt",
            file_path=f"uploads/{document_id}.txt",
            mime_type="text/plain",
            file_size=len(text.encode('utf-8')),
            status="processing",
            uploaded_at=datetime.utcnow()
        )
        db.add(document)
        db.commit()
        logger.info(f"Text document saved to database: {document_id}")
        
        logger.info("Starting Step 2: Preprocessing (text)")
        preprocessing_result = await step2_preprocessing.preprocess_text(
            text=text,
            chunking_strategy="dbscan"
        )
        
        logger.info("Starting Step 3: Embedding (text)")
        embedding_result = await step3_embedding.embed_and_index(
            chunks=preprocessing_result,
            document_id=document_id
        )
        
        # Save chunks to database
        for idx, chunk_data in enumerate(preprocessing_result):
            chunk = Chunk(
                id=f"{document_id}_chunk_{idx}",
                document_id=document_id,
                chunk_index=idx,
                text=chunk_data.get("text", ""),
                modality=chunk_data.get("modality", "text"),
                source=chunk_data.get("source", ""),
                created_at=datetime.utcnow()
            )
            db.add(chunk)
        
        # Update document status
        document.status = "completed"
        document.processed_at = datetime.utcnow()
        db.commit()
        logger.info(f"Saved {len(preprocessing_result)} chunks to database")
        
        result = {
            "status": "success",
            "document_id": document_id,
            "chunks_processed": embedding_result["chunks_indexed"],
            "message": "Text ingested and indexed successfully"
        }
        
        logger.info(f"Text ingestion complete: {result}")
        return result
        
    except Exception as e:
        logger.error(f"Text ingestion failed: {str(e)}")
        # Update document status to error if it was created
        try:
            if 'document_id' in locals():
                doc = db.query(Document).filter(Document.id == document_id).first()
                if doc:
                    doc.status = "error"
                    doc.error_message = str(e)
                    db.commit()
        except:
            pass
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/url")
async def ingest_url(url: str) -> Dict[str, Any]:
    logger.info(f"Received URL ingestion request: {url}")
    logger.warning("URL ingestion not yet implemented")
    raise HTTPException(status_code=501, detail="URL ingestion not implemented")

