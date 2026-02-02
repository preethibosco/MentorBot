import chromadb
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.documents import Document

class VectorStore:
    def __init__(self, persist_directory: str = None):
        """
        Initializes the VectorStore, which is a wrapper around ChromaDB.

        :param persist_directory: Path to persist ChromaDB data. If None, uses in-memory storage.
        """
        self.persist_directory = persist_directory
        self.embedding_function = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")

        if persist_directory:
            # Use persistent client
            self.client = chromadb.PersistentClient(path=persist_directory)
        else:
            # Use in-memory client
            self.client = chromadb.Client()

    def add_documents(self, documents: list[Document]):
        """
        Adds documents to the 'documents' collection in ChromaDB.
        """
        collection_name = "documents"

        # Check if collection exists
        try:
            collection = self.client.get_collection(collection_name)
            # Add to existing collection
            vector_store = Chroma(
                client=self.client,
                collection_name=collection_name,
                embedding_function=self.embedding_function
            )
            vector_store.add_documents(documents)
        except:
            # Create new collection
            Chroma.from_documents(
                documents=documents,
                embedding=self.embedding_function,
                collection_name=collection_name,
                client=self.client,
                persist_directory=self.persist_directory
            )