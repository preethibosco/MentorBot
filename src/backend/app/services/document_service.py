import os
import uuid
import subprocess
import logging
from pathlib import Path
from datetime import datetime
from sqlalchemy.orm import Session
from fastapi import UploadFile
from app.db.models.document import Document, DocumentStatus
from app.core.config import settings

logger = logging.getLogger(__name__)

class DocumentService:
    def __init__(self):
        """Initialize DocumentService"""
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)

    async def save_upload_file(self, upload_file: UploadFile, user_id: int, db: Session) -> Document:
        """
        Save uploaded file to disk and create database record.
        """
        file_path = None
        try:
            # Validate file extension
            file_ext = Path(upload_file.filename).suffix.lower()
            if file_ext not in settings.ALLOWED_EXTENSIONS:
                raise ValueError(f"File type {file_ext} not allowed. Allowed types: {settings.ALLOWED_EXTENSIONS}")

            # Generate unique filename
            unique_filename = f"{uuid.uuid4()}{file_ext}"
            file_path = self.upload_dir / unique_filename

            # Read file content
            content = await upload_file.read()
            file_size = len(content)

            # Check file size
            if file_size > settings.MAX_FILE_SIZE:
                raise ValueError(f"File size {file_size} exceeds maximum allowed size {settings.MAX_FILE_SIZE}")

            # Save file to disk
            with open(file_path, "wb") as f:
                f.write(content)

            logger.info(f"File saved: {file_path}")

            # Create database record
            document = Document(
                filename=unique_filename,
                original_filename=upload_file.filename,
                file_path=str(file_path),
                file_type=file_ext,
                file_size=file_size,
                uploaded_by=user_id,
                status=DocumentStatus.PENDING,
                uploaded_at=datetime.now()
            )

            db.add(document)
            db.commit()
            db.refresh(document)

            logger.info(f"Document record created: {document.id}")
            return document

        except Exception as e:
            logger.error(f"Error saving file: {str(e)}")
            # Clean up file if it was saved
            if file_path and file_path.exists():
                file_path.unlink()
            raise

    def trigger_ingestion(self, document: Document, db: Session) -> None:
        """
        Trigger the ingestion pipeline for a document.
        """
        try:
            logger.info(f"Starting ingestion for document {document.id}")

            # Update status to processing
            document.status = DocumentStatus.PROCESSING
            db.commit()

            # Get absolute path to ingestion script
            backend_dir = Path(__file__).parent.parent.parent.parent
            ingestion_script = (backend_dir / settings.INGESTION_SCRIPT_PATH).resolve()

            logger.info(f"Looking for ingestion script at: {ingestion_script}")

            if not ingestion_script.exists():
                # For testing, skip ingestion if script doesn't exist
                logger.warning(f"Ingestion script not found: {ingestion_script}. Marking as completed without processing.")
                document.status = DocumentStatus.COMPLETED
                document.processed_at = datetime.now()
                db.commit()
                return

            # Prepare command
            chroma_dir = Path(settings.CHROMA_PERSIST_DIRECTORY).absolute()

            # Get the ingestion directory and venv Python
            ingestion_dir = ingestion_script.parent.parent
            venv_python = ingestion_dir / "venv" / "bin" / "python"

            # Check if venv python exists, otherwise fall back to system python
            python_cmd = str(venv_python) if venv_python.exists() else "python"

            cmd = [
                python_cmd,
                "-m", "text_processor.main",  # Run as module to support relative imports
                "--file", str(Path(document.file_path).absolute()),
                "--chroma-dir", str(chroma_dir)
            ]

            # Set working directory to ingestion directory
            working_dir = ingestion_dir

            logger.info(f"Running ingestion command: {' '.join(cmd)}")
            logger.info(f"Working directory: {working_dir}")

            # Run ingestion script
            result = subprocess.run(
                cmd,
                cwd=str(working_dir),  # Set working directory for module imports
                capture_output=True,
                text=True,
                timeout=300  # 5 minutes timeout
            )

            if result.returncode == 0:
                # Update status to completed
                document.status = DocumentStatus.COMPLETED
                document.processed_at = datetime.now()
                logger.info(f"Ingestion completed for document {document.id}")
            else:
                # Update status to failed
                document.status = DocumentStatus.FAILED
                document.error_message = result.stderr
                logger.error(f"Ingestion failed for document {document.id}: {result.stderr}")

            db.commit()

        except subprocess.TimeoutExpired:
            logger.error(f"Ingestion timeout for document {document.id}")
            document.status = DocumentStatus.FAILED
            document.error_message = "Processing timeout"
            db.commit()
        except Exception as e:
            logger.error(f"Error in ingestion for document {document.id}: {str(e)}")
            document.status = DocumentStatus.FAILED
            document.error_message = str(e)
            db.commit()
            raise

    def get_document_status(self, document_id: int, db: Session) -> Document:
        """Get document status by ID"""
        document = db.query(Document).filter(Document.id == document_id).first()
        if not document:
            raise ValueError(f"Document {document_id} not found")
        return document

    def list_documents(self, user_id: int, db: Session) -> list[Document]:
        """List all documents for a user"""
        return db.query(Document).filter(Document.uploaded_by == user_id).order_by(Document.uploaded_at.desc()).all()

    def delete_document(self, document_id: int, db: Session) -> None:
        """Delete a document"""
        document = self.get_document_status(document_id, db)

        # Delete file from disk
        file_path = Path(document.file_path)
        if file_path.exists():
            file_path.unlink()
            logger.info(f"Deleted file: {file_path}")

        # Delete from database
        db.delete(document)
        db.commit()
        logger.info(f"Deleted document record: {document_id}")
