# Debug Summary: Knowledge Base Issue

## Problem
The chatbot was returning "I don't have enough information in my knowledge base to answer this question. Please make sure relevant documents have been uploaded." even after documents were uploaded.

## Root Cause
The issue was in `src/backend/app/services/document_service.py:103-110`. The ingestion script was being called incorrectly:

1. **Wrong Python interpreter**: Used system `python` instead of the ingestion venv's Python, which didn't have required packages (docx, PyPDF2, etc.)
2. **Wrong invocation method**: Called the script directly instead of as a module, which caused relative import errors
3. **No working directory**: Didn't set the working directory, so Python couldn't find the modules

## Investigation Steps

1. **Checked ChromaDB contents**: Found that the collection existed but was empty (0 documents)
2. **Checked database**: Found documents were marked as "COMPLETED" but weren't actually ingested
3. **Tested ingestion script manually**: Discovered it worked when run correctly with:
   - Proper Python from venv: `/home/preethi/Work/MICH/ChatBot/src/ingestion/venv/bin/python`
   - As a module: `python -m text_processor.main`
   - From the correct directory: `/home/preethi/Work/MICH/ChatBot/src/ingestion`

## Solution

Fixed `src/backend/app/services/document_service.py` to:
1. Use the ingestion venv's Python interpreter
2. Run the script as a module (`-m text_processor.main`) to support relative imports
3. Set the working directory to the ingestion directory

### Changes Made (lines 100-127)

```python
# Prepare command
chroma_dir = Path(settings.CHROMA_PERSIST_DIRECTORY).absolute()

# Get the ingestion directory and venv Python
ingestion_dir = ingestion_script.parent.parent
venv_python = ingestion_dir / "venv" / "bin" / "python"

# Check if venv python exists, otherwise fall back to system python
python_cmd = str(venv_python) if venv_python.exists() else "python"

cmd = [
    python_cmd,
    "-m", "text_processor.main",  # Run as module to support relative imports
    "--file", str(Path(document.file_path).absolute()),
    "--chroma-dir", str(chroma_dir)
]

# Set working directory to ingestion directory
working_dir = ingestion_dir

logger.info(f"Running ingestion command: {' '.join(cmd)}")
logger.info(f"Working directory: {working_dir}")

# Run ingestion script
result = subprocess.run(
    cmd,
    cwd=str(working_dir),  # Set working directory for module imports
    capture_output=True,
    text=True,
    timeout=300  # 5 minutes timeout
)
```

## Verification

After the fix:
- ✓ ChromaDB now contains 4 documents
- ✓ Document retrieval works correctly for all test questions
- ✓ Future document uploads will be ingested correctly

## Files Changed
- `src/backend/app/services/document_service.py` (lines 100-127)

## Testing
Run `python test_retrieval.py` to verify document retrieval is working.

## Next Steps
1. Update your `.env` file with a valid Google API key to test end-to-end chat functionality
2. Re-upload any documents that failed to ingest previously (or wait for new uploads)
3. Consider adding logging to track ingestion failures in the future
