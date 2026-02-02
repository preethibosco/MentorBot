from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.chat import ChatRequest, ChatResponse, ChatHistoryResponse, SaveChatHistoryRequest
from app.services.qa_service import QAService
from app.dependencies import get_db, get_qa_service
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/")
def post_message(
    request: ChatRequest,
    db: Session = Depends(get_db),
    qa_service: QAService = Depends(get_qa_service)
) -> ChatResponse:
    """
    Posts a message to the chat and gets a response with conversation context.
    """
    try:
        # Get recent chat history for context
        history = qa_service.get_chat_history(db, request.user_id)

        # Format last 5 messages as context
        chat_history_text = ""
        if history:
            recent_history = history[-5:] if len(history) > 5 else history
            chat_history_text = "\n".join([
                f"Q: {msg.question}\nA: {msg.answer}"
                for msg in recent_history
            ])

        # Get answer with conversation context
        answer = qa_service.get_answer(request.message, chat_history_text)

        # Save the conversation to the database
        save_request = SaveChatHistoryRequest(
            user_id=request.user_id,
            question=request.message,
            answer=answer
        )
        qa_service.save_message(db, save_request)

        return ChatResponse(response=answer)

    except Exception as e:
        logger.error(f"Error processing chat message: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing your question: {str(e)}")

@router.get("/history/{user_id}", response_model=ChatHistoryResponse)
def get_history(
    user_id: int,
    db: Session = Depends(get_db),
    qa_service: QAService = Depends(get_qa_service)
) -> ChatHistoryResponse:
    """
    Retrieves chat history for a given user.
    """
    try:
        history = qa_service.get_chat_history(db, user_id)
        return ChatHistoryResponse(history=history)
    except Exception as e:
        logger.error(f"Error retrieving chat history: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error retrieving chat history: {str(e)}")

@router.delete("/history/{user_id}")
def clear_history(
    user_id: int,
    db: Session = Depends(get_db),
    qa_service: QAService = Depends(get_qa_service)
):
    """
    Clears chat history for a given user.
    """
    try:
        qa_service.clear_chat_history(db, user_id)
        logger.info(f"Cleared chat history for user: {user_id}")
        return {"message": f"Chat history cleared for user {user_id}"}
    except Exception as e:
        logger.error(f"Error clearing chat history: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error clearing chat history: {str(e)}")
