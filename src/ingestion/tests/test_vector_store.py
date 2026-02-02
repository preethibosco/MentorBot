import pytest
import sys
import os
from langchain_core.documents import Document

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from text_processor.utils.vector_store import VectorStore

def test_vector_store_init():
    """Test that the VectorStore class initializes correctly."""
    vs = VectorStore()
    assert vs.client is not None

def test_add_documents():
    """Test that documents are added to the collection."""
    vs = VectorStore()
    docs = [Document(page_content="doc1"), Document(page_content="doc2")]
    
    # The collection name is hardcoded in the VectorStore class
    collection_name = "documents"
    
    # Ensure the collection is clean before the test
    if collection_name in [c.name for c in vs.client.list_collections()]:
        vs.client.delete_collection(name=collection_name)
    
    vs.add_documents(docs)
    
    collection = vs.client.get_collection(name=collection_name)
    assert collection.count() == 2
