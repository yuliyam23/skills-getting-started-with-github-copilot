"""Shared test fixtures and configuration."""

import pytest
from fastapi.testclient import TestClient
from src.app import app


@pytest.fixture
def client():
    """Provides a TestClient for testing the FastAPI application.
    
    Returns a fresh client instance for each test, ensuring test isolation.
    """
    return TestClient(app)
