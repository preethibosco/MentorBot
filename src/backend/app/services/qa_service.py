from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from sqlalchemy.orm import Session
from app.db.models.conversation import Conversation
from app.db.models.message import Message
from app.schemas.chat import ChatMessage, SaveChatHistoryRequest
from app.core.config import settings
from datetime import datetime
import logging

logger = logging.getLogger(__name__)

class QAService:
    def __init__(self):
        """
        Initializes the QA Service with ChromaDB persistence.
        """
        logger.info("Initializing QA Service...")
        self.embedding_function = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)
        self.vector_store = Chroma(
            collection_name="documents",
            embedding_function=self.embedding_function,
            persist_directory=settings.CHROMA_PERSIST_DIRECTORY
        )
        self.llm = ChatGoogleGenerativeAI(
            model=settings.LLM_MODEL,
            temperature=settings.LLM_TEMPERATURE,
            google_api_key=settings.GOOGLE_API_KEY
        )
        logger.info("QA Service initialized successfully")
        
        prompt_template = """You are an academic assistant helping students understand educational materials. Use the following pieces of context to answer the question at the end.

If you don't know the answer based on the provided context, just say that you don't know, don't try to make up an answer.

Context: {context}

Previous conversation:
{chat_history}

Question: {question}

Provide a clear and concise answer:"""
        self.prompt = PromptTemplate(
            template=prompt_template, input_variables=["context", "question", "chat_history"]
        )

    def get_answer(self, question: str, chat_history: str = "") -> str:
        """
        Gets an answer to a question from the QA chain with conversation context.
        """
        try:
            logger.info(f"Processing question: {question[:100]}...")

            # Retrieve relevant documents
            retriever = self.vector_store.as_retriever(search_kwargs={"k": 5})
            docs = retriever.invoke(question)

            if not docs:
                logger.warning("No relevant documents found in vector store")
                return "I don't have enough information in my knowledge base to answer this question. Please make sure relevant documents have been uploaded."

            # Build context from retrieved documents
            context = "\n\n".join([doc.page_content for doc in docs])

            # Use the prompt with chat history
            prompt_text = self.prompt.format(
                context=context,
                question=question,
                chat_history=chat_history
            )

            # Get response from LLM
            response = self.llm.invoke(prompt_text)
            answer = response.content if hasattr(response, 'content') else str(response)

            logger.info("Answer generated successfully")
            return answer

        except Exception as e:
            logger.error(f"Error generating answer: {str(e)}")
            raise

    def save_message(self, db: Session, chat_data: SaveChatHistoryRequest):
        """
        Saves a chat message (question and answer) to the database.
        """
        conversation = db.query(Conversation).filter(Conversation.user_id == chat_data.user_id).first()
        if not conversation:
            conversation = Conversation(user_id=chat_data.user_id)
            db.add(conversation)
            db.commit()
            db.refresh(conversation)

        message = Message(
            conversation_id=conversation.id,
            question=chat_data.question,
            answer=chat_data.answer,
            timestamp=datetime.now()
        )
        db.add(message)
        db.commit()
        db.refresh(message)
        return message

    def get_chat_history(self, db: Session, user_id: int) -> list[ChatMessage]:
        """
        Retrieves chat history for a given user.
        """
        conversation = db.query(Conversation).filter(Conversation.user_id == user_id).first()
        if not conversation:
            return []

        messages = db.query(Message).filter(Message.conversation_id == conversation.id).order_by(Message.timestamp).all()
        return [ChatMessage(user_id=user_id, question=msg.question, answer=msg.answer, timestamp=msg.timestamp) for msg in messages]

    def clear_chat_history(self, db: Session, user_id: int):
        """
        Clears all chat history for a given user.
        """
        conversation = db.query(Conversation).filter(Conversation.user_id == user_id).first()
        if conversation:
            # Delete all messages in this conversation
            db.query(Message).filter(Message.conversation_id == conversation.id).delete()
            db.commit()
            logger.info(f"Cleared chat history for user {user_id}")
