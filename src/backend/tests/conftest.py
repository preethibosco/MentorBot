import pytest
import sys
from pathlib import Path

# Add the backend app directory to the Python path
backend_dir = Path(__file__).parent.parent
sys.path.insert(0, str(backend_dir))
