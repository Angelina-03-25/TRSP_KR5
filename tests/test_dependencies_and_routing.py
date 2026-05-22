from fastapi.testclient import TestClient

def test_users_me(client: TestClient):
    r = client.get("/users/me", headers={"X-User-Id": "10", "X-User-Role": "user"})
    assert r.status_code == 200
    assert r.json()["id"] == 10

def test_missing_user_id(client: TestClient):
    r = client.get("/users/me")
    assert r.status_code == 401

def test_admin_stats_forbidden(client: TestClient):
    client.post("/tasks", json={"title": "T", "priority": 1}, headers={"X-User-Id": "1", "X-User-Role": "user"})
    r = client.get("/admin/stats", headers={"X-User-Id": "1", "X-User-Role": "user"})
    assert r.status_code == 403

def test_admin_stats_allowed(client: TestClient):
    client.post("/tasks", json={"title": "T", "priority": 1}, headers={"X-User-Id": "1", "X-User-Role": "admin"})
    r = client.get("/admin/stats", headers={"X-User-Id": "1", "X-User-Role": "admin"})
    assert r.status_code == 200
    assert r.json()["total_tasks"] == 1

def test_user_cannot_delete_other(client: TestClient):
    client.post("/tasks", json={"title": "T", "priority": 1}, headers={"X-User-Id": "5", "X-User-Role": "user"})
    r = client.delete("/tasks/1", headers={"X-User-Id": "2", "X-User-Role": "user"})
    assert r.status_code == 404

def test_admin_can_delete_other(client: TestClient):
    client.post("/tasks", json={"title": "T", "priority": 1}, headers={"X-User-Id": "5", "X-User-Role": "user"})
    r = client.delete("/admin/tasks/1", headers={"X-User-Id": "1", "X-User-Role": "admin"})
    assert r.status_code == 204