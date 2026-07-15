import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.config import settings


# This fixture creates a test client we can use to send fake HTTP requests
@pytest.fixture
def client():
    return TestClient(app)


# This fixture gives us the correct API key from the settings
@pytest.fixture
def valid_api_key():
    return settings.api_key
