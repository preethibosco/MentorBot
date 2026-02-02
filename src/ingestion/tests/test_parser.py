import pytest
import sys
import os

# Add the project root to the python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from text_processor.utils.parser import parse_file

def test_parse_txt():
    content = parse_file('ChatBot/src/ingestion/tests/test_files/test.txt')
    assert "This is a test text file." in content

def test_parse_pdf():
    content = parse_file('ChatBot/src/ingestion/tests/test_files/test.pdf')
    # This is a bit brittle, as PDF text extraction can be weird.
    # For this test file, it seems to add extra newlines.
    assert "This is a test pdf file." in content

def test_parse_docx():
    content = parse_file('ChatBot/src/ingestion/tests/test_files/test.docx')
    assert "This is a test docx file." in content

def test_unsupported_file_type():
    with pytest.raises(ValueError, match="Unsupported file type: .unsupported"):
        parse_file('ChatBot/src/ingestion/tests/test_files/test.unsupported')
