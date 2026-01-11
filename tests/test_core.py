import pytest
from io import BytesIO
from app.logic import split_pdf

# Mock a simple PDF file structure for testing logic
# In a real scenario, we might load a generated sample
def test_metadata_structure():
    # We are testing that the function exists and doesn't crash on import
    from app.logic import extract_metadata
    assert extract_metadata is not None

def test_ai_engine_load():
    # Test if AI model loads without crashing
    from app.ai_engine import LocalSearchEngine
    engine = LocalSearchEngine()
    assert engine.model is not None