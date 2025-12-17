# tests/conftest.py
import sys
import os
import pytest
from fastapi.testclient import TestClient

# Add project root to PYTHONPATH
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from app.main import create_app

@pytest.fixture
def client():
    app = create_app()
    return TestClient(app)
