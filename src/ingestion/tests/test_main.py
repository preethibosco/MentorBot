import pytest
import sys
import os
import chromadb

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from text_processor.main import handler

def test_handler():
    """Test the main handler function as an integration test."""
    
    # Use a real file
    file_path = 'ChatBot/src/ingestion/tests/test_files/test.txt'
    
    # Ensure the collection is clean before the test
    client = chromadb.Client()
    collection_name = "documents"
    if collection_name in [c.name for c in client.list_collections()]:
        client.delete_collection(name=collection_name)
        
    event = {'file_path': file_path}
    context = {}
    
    response = handler(event, context)
    
    assert response['statusCode'] == 200
    
    # Verify that the document was chunked and added to the vector store
    collection = client.get_collection(name=collection_name)
    assert collection.count() > 0

