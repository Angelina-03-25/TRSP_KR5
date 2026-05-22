import pytest
from fastapi.testclient import TestClient

def test_ws_join_and_send(client: TestClient):
    with client.websocket_connect("/ws/rooms/test?username=alice") as ws:
        ws.send_json({"type": "message", "text": "Hello"})
        data = ws.receive_json()
        assert data["type"] == "message"
        assert data["username"] == "alice"

def test_ws_broadcast_two_clients(client: TestClient):
    with client.websocket_connect("/ws/rooms/test?username=alice") as ws1, \
         client.websocket_connect("/ws/rooms/test?username=bob") as ws2:
        ws1.send_json({"type": "message", "text": "Hi Bob"})
        msg_alice = ws1.receive_json()
        msg_bob = ws2.receive_json()
        assert msg_alice["text"] == "Hi Bob"
        assert msg_bob["text"] == "Hi Bob"

def test_ws_isolation(client: TestClient):
    with client.websocket_connect("/ws/rooms/roomA?username=alice") as ws1, \
         client.websocket_connect("/ws/rooms/roomB?username=bob") as ws2:
        ws1.send_json({"type": "message", "text": "Secret"})
        data = ws1.receive_json()
        assert data["text"] == "Secret"

def test_ws_long_message(client: TestClient):
    with client.websocket_connect("/ws/rooms/test?username=alice") as ws:
        ws.send_json({"type": "message", "text": "A" * 301})
        data = ws.receive_json()
        assert data["type"] == "error"

def test_ws_disconnect(client: TestClient):
    with client.websocket_connect("/ws/rooms/test?username=alice") as ws:
        pass
    r = client.get("/rooms/test/users")
    assert r.json()["users"] == []

def test_ws_invalid_username(client: TestClient):
    with pytest.raises(Exception):
        with client.websocket_connect("/ws/rooms/test?username=   ") as ws:
            ws.receive_json()