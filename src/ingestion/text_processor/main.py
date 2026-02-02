import argparse
import sys
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter
from .utils.parser import parse_file
from .utils.vector_store import VectorStore

def process_file(file_path: str, chroma_dir: str = None):
    """
    Process a file and add it to the vector store.

    :param file_path: Path to the file to process
    :param chroma_dir: Path to ChromaDB persistence directory
    :return: Dictionary with status code and message
    """
    try:
        # 1. Parse the file
        print(f"Parsing file: {file_path}")
        text_content = parse_file(file_path)

        if not text_content:
            return {
                "statusCode": 400,
                "body": "No text content extracted from file"
            }

        # 2. Chunk the text
        print(f"Chunking text content...")
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=2000, chunk_overlap=400)
        documents = text_splitter.create_documents([text_content])
        print(f"Created {len(documents)} document chunks")

        # 3. Add to vector store
        print(f"Adding documents to vector store...")
        vector_store = VectorStore(persist_directory=chroma_dir)
        vector_store.add_documents(documents)

        print(f"Successfully processed and ingested {file_path}")
        return {
            "statusCode": 200,
            "body": f"Successfully processed and ingested {file_path}"
        }

    except Exception as e:
        print(f"Error processing file {file_path}: {e}")
        return {
            "statusCode": 500,
            "body": f"Error processing file: {e}"
        }

def handler(event, context):
    """
    Main handler for the serverless function.

    :param event: The event dictionary. For example: {"file_path": "path/to/file", "chroma_dir": "path/to/chroma"}
    :param context: The context dictionary.
    """

    file_path = event.get("file_path")
    chroma_dir = event.get("chroma_dir")

    if not file_path:
        return {
            "statusCode": 400,
            "body": "File path not provided in the event."
        }

    return process_file(file_path, chroma_dir)

def main():
    """
    Command-line interface for the ingestion script.
    """
    parser = argparse.ArgumentParser(description="Ingest documents into vector store")
    parser.add_argument("--file", required=True, help="Path to the file to process")
    parser.add_argument("--chroma-dir", required=False, help="Path to ChromaDB persistence directory")

    args = parser.parse_args()

    # Validate file exists
    if not Path(args.file).exists():
        print(f"Error: File not found: {args.file}")
        sys.exit(1)

    # Process the file
    result = process_file(args.file, args.chroma_dir)

    # Exit with appropriate status code
    if result["statusCode"] == 200:
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()