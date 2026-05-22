import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.dependencies import storage_instance

@pytest.fixture
def client():
    storage_instance.clear()
    with TestClient(app) as c:
        yield c