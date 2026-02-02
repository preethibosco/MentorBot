from sqlalchemy import Column, Integer, String, DateTime, Enum
from app.db.models.base import Base
from datetime import datetime
import enum

class DocumentStatus(str, enum.Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    original_filename = Column(String)
    file_path = Column(String)
    file_type = Column(String)
    file_size = Column(Integer)
    uploaded_by = Column(Integer, index=True)  # Foreign key to User
    status = Column(Enum(DocumentStatus), default=DocumentStatus.PENDING)
    uploaded_at = Column(DateTime, default=datetime.now)
    processed_at = Column(DateTime, nullable=True)
    error_message = Column(String, nullable=True)
