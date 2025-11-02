from fastapi import APIRouter, HTTPException, Depends
from typing import Dict, Any, List
from loguru import logger
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.services.database import get_db_session
from app.models.document import Document, Chunk
from datetime import datetime

router = APIRouter()

@router.get("/list")
async def list_documents(db: Session = Depends(get_db_session)) -> List[Dict[str, Any]]:
    """List all uploaded documents"""
    try:
        logger.info("Fetching all documents from database")
        documents = db.query(Document).order_by(Document.uploaded_at.desc()).all()
        
        result = []
        for doc in documents:
            # Count chunks for this document
            chunk_count = db.query(Chunk).filter(Chunk.document_id == doc.id).count()
            
            result.append({
                "id": doc.id,
                "filename": doc.filename,
                "file_path": doc.file_path,
                "mime_type": doc.mime_type,
                "file_size": doc.file_size,
                "status": doc.status,
                "uploaded_at": doc.uploaded_at.isoformat() if doc.uploaded_at else None,
                "processed_at": doc.processed_at.isoformat() if doc.processed_at else None,
                "chunk_count": chunk_count,
                "error_message": doc.error_message
            })
        
        logger.info(f"Found {len(result)} documents")
        return result
        
    except Exception as e:
        logger.error(f"Failed to list documents: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{document_id}")
async def get_document(document_id: str, db: Session = Depends(get_db_session)) -> Dict[str, Any]:
    """Get a specific document by ID"""
    try:
        logger.info(f"Fetching document: {document_id}")
        document = db.query(Document).filter(Document.id == document_id).first()
        
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Get chunks
        chunks = db.query(Chunk).filter(Chunk.document_id == document_id).all()
        
        result = {
            "id": document.id,
            "filename": document.filename,
            "file_path": document.file_path,
            "mime_type": document.mime_type,
            "file_size": document.file_size,
            "status": document.status,
            "uploaded_at": document.uploaded_at.isoformat() if document.uploaded_at else None,
            "processed_at": document.processed_at.isoformat() if document.processed_at else None,
            "chunk_count": len(chunks),
            "error_message": document.error_message,
            "chunks": [
                {
                    "id": chunk.id,
                    "chunk_index": chunk.chunk_index,
                    "text": chunk.text[:200] + "..." if len(chunk.text) > 200 else chunk.text,
                    "modality": chunk.modality,
                    "source": chunk.source
                }
                for chunk in chunks
            ]
        }
        
        logger.info(f"Document found with {len(chunks)} chunks")
        return result
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to get document: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/{document_id}")
async def delete_document(document_id: str, db: Session = Depends(get_db_session)) -> Dict[str, str]:
    """Delete a document and its chunks"""
    try:
        logger.info(f"Deleting document: {document_id}")
        
        # Delete chunks first
        chunks_deleted = db.query(Chunk).filter(Chunk.document_id == document_id).delete()
        logger.info(f"Deleted {chunks_deleted} chunks")
        
        # Delete document
        document = db.query(Document).filter(Document.id == document_id).first()
        if not document:
            raise HTTPException(status_code=404, detail="Document not found")
        
        # Delete physical file if it exists
        import os
        if os.path.exists(document.file_path):
            os.remove(document.file_path)
            logger.info(f"Deleted file: {document.file_path}")
        
        db.delete(document)
        db.commit()
        
        logger.info(f"Document deleted successfully: {document_id}")
        return {"status": "success", "message": "Document deleted"}
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Failed to delete document: {str(e)}")
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/stats/summary")
async def get_stats(db: Session = Depends(get_db_session)) -> Dict[str, Any]:
    """Get statistics about documents"""
    try:
        total_docs = db.query(Document).count()
        total_chunks = db.query(Chunk).count()
        
        status_counts = {}
        statuses = db.query(Document.status, func.count(Document.id)).group_by(Document.status).all()
        for status, count in statuses:
            status_counts[status] = count
        
        return {
            "total_documents": total_docs,
            "total_chunks": total_chunks,
            "by_status": status_counts
        }
    except Exception as e:
        logger.error(f"Failed to get stats: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

logger.info("Documents router initialized")
