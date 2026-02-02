#!/usr/bin/env python
"""
End-to-end test script for the Academic Chatbot backend.
This script tests the complete flow: user creation, document upload, ingestion, and Q&A.
"""

import requests
import time
import sys

BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test health check endpoint"""
    print("Testing health check...")
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200
    print("✓ Health check passed")

def test_create_user():
    """Test user creation"""
    print("\nTesting user creation...")
    response = requests.post(
        f"{BASE_URL}/api/v1/users/",
        json={"username": "testuser", "email": "test@example.com"}
    )
    if response.status_code == 200:
        user_data = response.json()
        print(f"✓ User created: ID={user_data['id']}, Username={user_data['username']}")
        return user_data['id']
    elif response.status_code == 400 and "already registered" in response.json()['detail']:
        print("User already exists, fetching user list...")
        response = requests.get(f"{BASE_URL}/api/v1/users/")
        users = response.json()
        if users:
            print(f"✓ Using existing user: ID={users[0]['id']}")
            return users[0]['id']
    else:
        print(f"✗ Failed to create user: {response.text}")
        sys.exit(1)

def test_upload_document():
    """Test document upload"""
    print("\nTesting document upload...")

    # Create a sample text document
    content = """
    Machine Learning is a subset of artificial intelligence that enables systems to learn and improve from experience without being explicitly programmed.

    Key concepts in Machine Learning include:
    1. Supervised Learning: Learning from labeled training data
    2. Unsupervised Learning: Finding patterns in unlabeled data
    3. Reinforcement Learning: Learning through trial and error

    Popular algorithms include:
    - Linear Regression
    - Decision Trees
    - Neural Networks
    - Support Vector Machines

    Applications of Machine Learning include image recognition, natural language processing, recommendation systems, and autonomous vehicles.
    """

    files = {"file": ("ml_basics.txt", content.encode(), "text/plain")}
    response = requests.post(f"{BASE_URL}/api/v1/documents/upload", files=files)

    if response.status_code == 200:
        doc_data = response.json()
        print(f"✓ Document uploaded: ID={doc_data['id']}, Filename={doc_data['original_filename']}")
        return doc_data['id']
    else:
        print(f"✗ Failed to upload document: {response.text}")
        sys.exit(1)

def test_document_status(doc_id):
    """Test document status checking"""
    print(f"\nChecking document {doc_id} status...")

    max_attempts = 30
    for i in range(max_attempts):
        response = requests.get(f"{BASE_URL}/api/v1/documents/status/{doc_id}")
        if response.status_code == 200:
            status_data = response.json()
            print(f"  Status: {status_data['status']}")

            if status_data['status'] == 'completed':
                print("✓ Document processing completed")
                return True
            elif status_data['status'] == 'failed':
                print(f"✗ Document processing failed: {status_data.get('error_message')}")
                return False

            time.sleep(2)
        else:
            print(f"✗ Failed to get status: {response.text}")
            return False

    print("✗ Document processing timed out")
    return False

def test_chat(user_id):
    """Test chat functionality"""
    print(f"\nTesting chat for user {user_id}...")

    questions = [
        "What is Machine Learning?",
        "What are the key concepts in Machine Learning?",
        "Can you list some popular ML algorithms?"
    ]

    for question in questions:
        print(f"\nQ: {question}")
        response = requests.post(
            f"{BASE_URL}/api/v1/chat/",
            json={"message": question, "user_id": user_id}
        )

        if response.status_code == 200:
            answer = response.json()['response']
            print(f"A: {answer[:200]}...")
            print("✓ Chat response received")
        else:
            print(f"✗ Failed to get chat response: {response.text}")

def test_chat_history(user_id):
    """Test chat history retrieval"""
    print(f"\nTesting chat history for user {user_id}...")
    response = requests.get(f"{BASE_URL}/api/v1/chat/history/{user_id}")

    if response.status_code == 200:
        history = response.json()['history']
        print(f"✓ Retrieved {len(history)} chat messages")
        return True
    else:
        print(f"✗ Failed to get chat history: {response.text}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Academic Chatbot Backend - End-to-End Test")
    print("=" * 60)

    try:
        # Test health check
        test_health_check()

        # Test user creation
        user_id = test_create_user()

        # Test document upload
        doc_id = test_upload_document()

        # Test document processing status
        success = test_document_status(doc_id)

        if success:
            # Test chat
            test_chat(user_id)

            # Test chat history
            test_chat_history(user_id)

        print("\n" + "=" * 60)
        print("All tests completed!")
        print("=" * 60)

    except Exception as e:
        print(f"\n✗ Test failed with error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
