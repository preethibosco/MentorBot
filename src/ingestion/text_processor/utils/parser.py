import os
import docx
import PyPDF2

def parse_file(file_path: str) -> str:
    """
    Parses a file and returns its text content.
    Supports .txt, .pdf, and .docx files.
    """
    _, extension = os.path.splitext(file_path)
    
    if extension == ".txt":
        with open(file_path, 'r') as f:
            return f.read()
    elif extension == ".pdf":
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ""
            for page in reader.pages:
                text += page.extract_text()
            return text
    elif extension == ".docx":
        doc = docx.Document(file_path)
        text = ""
        for para in doc.paragraphs:
            text += para.text + "\n"
        return text
    else:
        raise ValueError(f"Unsupported file type: {extension}")