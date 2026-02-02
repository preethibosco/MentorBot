from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.services.qa_service import QAService
from app.services.document_service import DocumentService

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_qa_service() -> QAService:
    return QAService()

def get_document_service() -> DocumentService:
    return DocumentService()
