from fastapi import APIRouter, UploadFile, File, Depends, HTTPException, BackgroundTasks
from sqlalchemy.orm import Session
from app.dependencies import get_db, get_document_service
from app.services.document_service import DocumentService
from app.schemas.document import DocumentUploadResponse, DocumentListResponse, DocumentStatusResponse
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(
    file: UploadFile = File(...),
    user_id: int = 1,  # TODO: Get from authentication
    background_tasks: BackgroundTasks = BackgroundTasks(),
    db: Session = Depends(get_db),
    document_service: DocumentService = Depends(get_document_service)
):
    """
    Upload a document and trigger ingestion pipeline.
    """
    try:
        # Save file and create database record
        document = await document_service.save_upload_file(file, user_id, db)

        # Trigger ingestion in background
        background_tasks.add_task(document_service.trigger_ingestion, document, db)

        logger.info(f"Document {document.id} uploaded, ingestion started in background")

        return DocumentUploadResponse(
            id=document.id,
            filename=document.filename,
            original_filename=document.original_filename,
            file_type=document.file_type,
            file_size=document.file_size,
            status=document.status,
            uploaded_at=document.uploaded_at
        )

    except ValueError as e:
        logger.error(f"Validation error: {str(e)}")
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        logger.error(f"Error uploading document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error uploading document: {str(e)}")

@router.get("/status/{document_id}", response_model=DocumentStatusResponse)
def get_document_status(
    document_id: int,
    db: Session = Depends(get_db),
    document_service: DocumentService = Depends(get_document_service)
):
    """
    Get the processing status of a document.
    """
    try:
        document = document_service.get_document_status(document_id, db)
        return DocumentStatusResponse(
            id=document.id,
            filename=document.filename,
            status=document.status,
            uploaded_at=document.uploaded_at,
            processed_at=document.processed_at,
            error_message=document.error_message
        )
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error getting document status: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error getting document status: {str(e)}")

@router.get("/list/{user_id}", response_model=DocumentListResponse)
def list_documents(
    user_id: int,
    db: Session = Depends(get_db),
    document_service: DocumentService = Depends(get_document_service)
):
    """
    List all documents for a user.
    """
    try:
        documents = document_service.list_documents(user_id, db)
        return DocumentListResponse(
            documents=[
                DocumentUploadResponse(
                    id=doc.id,
                    filename=doc.filename,
                    original_filename=doc.original_filename,
                    file_type=doc.file_type,
                    file_size=doc.file_size,
                    status=doc.status,
                    uploaded_at=doc.uploaded_at
                )
                for doc in documents
            ]
        )
    except Exception as e:
        logger.error(f"Error listing documents: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error listing documents: {str(e)}")

@router.delete("/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db),
    document_service: DocumentService = Depends(get_document_service)
):
    """
    Delete a document.
    """
    try:
        document_service.delete_document(document_id, db)
        return {"message": f"Document {document_id} deleted successfully"}
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        logger.error(f"Error deleting document: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error deleting document: {str(e)}")
