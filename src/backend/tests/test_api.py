import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.db.models.base import Base
from app.dependencies import get_db
import os

# Create test database
TEST_DATABASE_URL = "sqlite:///./test_db.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create tables
Base.metadata.create_all(bind=engine)

def override_get_db():
    """
    Override database dependency for testing.
    """
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

def test_root():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_create_user():
    """Test user creation"""
    response = client.post(
        "/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "testuser"
    assert data["email"] == "test@example.com"
    assert "id" in data

def test_get_user():
    """Test getting a user"""
    # Create user first
    create_response = client.post(
        "/api/v1/users/",
        json={"username": "getuser", "email": "getuser@example.com"}
    )
    user_id = create_response.json()["id"]

    # Get user
    response = client.get(f"/api/v1/users/{user_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == user_id
    assert data["username"] == "getuser"

def test_list_users():
    """Test listing users"""
    response = client.get("/api/v1/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_chat_without_documents():
    """Test chat endpoint without documents"""
    response = client.post(
        "/api/v1/chat/",
        json={"message": "What is machine learning?", "user_id": 1}
    )
    assert response.status_code == 200
    assert "response" in response.json()

def test_chat_history():
    """Test getting chat history"""
    # First send a message
    client.post(
        "/api/v1/chat/",
        json={"message": "Test question", "user_id": 1}
    )

    # Get history
    response = client.get("/api/v1/chat/history/1")
    assert response.status_code == 200
    assert "history" in response.json()

def test_document_upload():
    """Test document upload"""
    # Create a test file
    test_file_content = b"This is a test document content for testing purposes."
    files = {"file": ("test.txt", test_file_content, "text/plain")}

    response = client.post("/api/v1/documents/upload", files=files)
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["original_filename"] == "test.txt"

def test_document_status():
    """Test getting document status"""
    # Upload a document first
    test_file_content = b"Test content"
    files = {"file": ("status_test.txt", test_file_content, "text/plain")}
    upload_response = client.post("/api/v1/documents/upload", files=files)
    doc_id = upload_response.json()["id"]

    # Get status
    response = client.get(f"/api/v1/documents/status/{doc_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == doc_id

def test_list_documents():
    """Test listing documents"""
    response = client.get("/api/v1/documents/list/1")
    assert response.status_code == 200
    assert "documents" in response.json()

def test_invalid_file_type():
    """Test uploading invalid file type"""
    files = {"file": ("test.exe", b"invalid", "application/x-msdownload")}
    response = client.post("/api/v1/documents/upload", files=files)
    assert response.status_code == 400

@pytest.fixture(scope="module", autouse=True)
def cleanup():
    """Cleanup test database after tests"""
    yield
    # Remove test database
    if os.path.exists("test_db.db"):
        os.remove("test_db.db")
