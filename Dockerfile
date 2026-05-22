import os
from fastapi.testclient import TestClient

def test_health(client: TestClient):
    os.environ["APP_ENV"] = "docker"
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"
    assert r.json()["env"] == "docker"