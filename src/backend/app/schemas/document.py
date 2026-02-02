from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class DocumentUploadResponse(BaseModel):
    id: int
    filename: str
    original_filename: str
    file_type: str
    file_size: int
    status: str
    uploaded_at: datetime

    class Config:
        from_attributes = True

class DocumentListResponse(BaseModel):
    documents: list[DocumentUploadResponse]

class DocumentStatusResponse(BaseModel):
    id: int
    filename: str
    status: str
    uploaded_at: datetime
    processed_at: Optional[datetime] = None
    error_message: Optional[str] = None

    class Config:
        from_attributes = True
