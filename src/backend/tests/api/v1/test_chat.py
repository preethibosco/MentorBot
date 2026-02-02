import pytest
from starlette.testclient import TestClient
from unittest.mock import MagicMock
import sys
import os
from sqlalchemy.orm import Session # Added import for Session
from langchain_core.runnables import Runnable # Import Runnable

# Define a mock class that inherits from MagicMock and Runnable
class MockRunnableLLM(MagicMock, Runnable):
    def invoke(self, input, config=None):
        # The actual implementation of invoke will be set by the test function
        pass

# Set a dummy database URL for testing
os.environ['DATABASE_URL'] = 'sqlite:///./test.db' # Use a file-based SQLite for persistence across test functions

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from app.main import app as fastapi_app
from app.db.session import SessionLocal, init_db
from app.db.models.user import Base # Import Base from one of the model files
from app.dependencies import get_db, get_qa_service
from app.services.qa_service import QAService

@pytest.fixture(name="db_session")
def db_session_fixture():
    """Fixture for a test database session."""
    init_db()
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Ensure all tables are dropped for clean slate after each test
        Base.metadata.drop_all(bind=SessionLocal().bind)


@pytest.fixture(name="mock_llm")
def mock_llm_fixture():
    """Fixture to mock the LLM component of QAService."""
    return MagicMock()

@pytest.fixture(name="client")
def client_fixture(db_session: Session, mock_llm: MagicMock):
    """Fixture for TestClient that overrides the get_db and get_qa_service dependencies."""
    def override_get_db():
        yield db_session
    
    # Create a QAService instance and set its llm attribute to the mock_llm
    def override_get_qa_service():
        qa_service_instance = QAService()
        qa_service_instance.llm = mock_llm
        return qa_service_instance

    fastapi_app.dependency_overrides[get_db] = override_get_db
    fastapi_app.dependency_overrides[get_qa_service] = override_get_qa_service
    with TestClient(fastapi_app) as client:
        yield client
    fastapi_app.dependency_overrides.clear()

def test_post_message(client: TestClient, mock_llm: MagicMock):
    """Test the chat endpoint and ensure it saves history."""
    mock_llm.invoke.return_value = "This is a test answer from LLM."

    response = client.post("/api/v1/chat/", json={"message": "Hello", "user_id": 1})
    assert response.status_code == 200
    assert response.json()["response"] == "This is a test answer from LLM."
    
    # Verify that the message was saved
    history_response = client.get("/api/v1/chat/history/1")
    assert history_response.status_code == 200
    history = history_response.json()["history"]
    assert len(history) == 1
    assert history[0]["question"] == "Hello"
    assert history[0]["answer"] == "This is a test answer from LLM."
    assert history[0]["user_id"] == 1


def test_get_chat_history(client: TestClient, mock_llm: MagicMock):
    """Test retrieving chat history for a user."""
    mock_llm.invoke.return_value = "Test Answer 1"

    # Post a message to create history
    client.post("/api/v1/chat/", json={"message": "Question 1", "user_id": 2})

    mock_llm.invoke.return_value = "Test Answer 2"
    client.post("/api/v1/chat/", json={"message": "Question 2", "user_id": 2})

    response = client.get("/api/v1/chat/history/2")
    assert response.status_code == 200
    history = response.json()["history"]
    
    assert len(history) == 2
    assert history[0]["question"] == "Question 1"
    assert history[0]["answer"] == "Test Answer 1"
    assert history[1]["question"] == "Question 2"
    assert history[1]["answer"] == "Test Answer 2"
