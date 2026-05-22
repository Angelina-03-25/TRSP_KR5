from fastapi.testclient import TestClient

def test_create_task(client: TestClient):
    r = client.post("/tasks", json={"title": "Task One", "priority": 3}, headers={"X-User-Id": "1"})
    assert r.status_code == 201
    assert r.json()["id"] == 1

def test_create_task_invalid_title(client: TestClient):
    r = client.post("/tasks", json={"title": "AB", "priority": 3}, headers={"X-User-Id": "1"})
    assert r.status_code == 422

def test_missing_header(client: TestClient):
    r = client.post("/tasks", json={"title": "Task", "priority": 3})
    assert r.status_code == 401

def test_list_tasks_owner_only(client: TestClient):
    client.post("/tasks", json={"title": "My Task", "priority": 2}, headers={"X-User-Id": "1"})
    client.post("/tasks", json={"title": "Other Task", "priority": 2}, headers={"X-User-Id": "2"})
    r = client.get("/tasks", headers={"X-User-Id": "1"})
    assert len(r.json()) == 1
    assert r.json()[0]["owner_id"] == 1

def test_filter_tasks(client: TestClient):
    client.post("/tasks", json={"title": "Low", "priority": 1, "status": "todo"}, headers={"X-User-Id": "1"})
    client.post("/tasks", json={"title": "High", "priority": 5, "status": "done"}, headers={"X-User-Id": "1"})
    r = client.get("/tasks?min_priority=4&status=done", headers={"X-User-Id": "1"})
    assert len(r.json()) == 1

def test_update_status(client: TestClient):
    client.post("/tasks", json={"title": "Upd", "priority": 1}, headers={"X-User-Id": "1"})
    r = client.patch("/tasks/1/status", json={"status": "done"}, headers={"X-User-Id": "1"})
    assert r.status_code == 200
    assert r.json()["status"] == "done"

def test_get_not_found_or_other(client: TestClient):
    client.post("/tasks", json={"title": "Other", "priority": 1}, headers={"X-User-Id": "2"})
    r = client.get("/tasks/1", headers={"X-User-Id": "1"})
    assert r.status_code == 404

def test_delete_task(client: TestClient):
    client.post("/tasks", json={"title": "Del", "priority": 1}, headers={"X-User-Id": "1"})
    r = client.delete("/tasks/1", headers={"X-User-Id": "1"})
    assert r.status_code == 204
    r2 = client.get("/tasks/1", headers={"X-User-Id": "1"})
    assert r2.status_code == 404