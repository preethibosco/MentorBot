from pydantic import BaseModel
from datetime import datetime

class ChatRequest(BaseModel):
    message: str
    user_id: int

class ChatResponse(BaseModel):
    response: str

class ChatMessage(BaseModel):
    user_id: int
    question: str
    answer: str
    timestamp: datetime = datetime.now()

    class Config:
        from_attributes = True

class ChatHistoryResponse(BaseModel):
    history: list[ChatMessage]

class SaveChatHistoryRequest(BaseModel):
    user_id: int
    question: str
    answer: str
