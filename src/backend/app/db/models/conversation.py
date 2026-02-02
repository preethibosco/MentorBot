from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.db.models.base import Base
from datetime import datetime

class Conversation(Base):
    __tablename__ = "conversations"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, index=True) # This will link to the User model eventually
    created_at = Column(DateTime, default=datetime.now)

    messages = relationship("Message", back_populates="conversation")