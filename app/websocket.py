from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict, List
import json

class RoomManager:
    def __init__(self):
        self.rooms: Dict[str, Dict[str, WebSocket]] = {}

    def connect(self, room_id: str, username: str, websocket: WebSocket):
        if room_id not in self.rooms:
            self.rooms[room_id] = {}
        self.rooms[room_id][username] = websocket

    def disconnect(self, room_id: str, username: str, websocket: WebSocket):
        if room_id in self.rooms and username in self.rooms[room_id]:
            del self.rooms[room_id][username]
            if not self.rooms[room_id]:
                del self.rooms[room_id]

    def broadcast(self, room_id: str, payload: dict):
        if room_id in self.rooms:
            msg = json.dumps(payload)
            dead_clients = []
            for username, ws in self.rooms[room_id].items():
                try:
                    ws.send_text(msg)
                except Exception:
                    dead_clients.append(username)
            for username in dead_clients:
                self.disconnect(room_id, username, self.rooms[room_id].get(username))

    def get_users(self, room_id: str) -> List[str]:
        return list(self.rooms.get(room_id, {}).keys())

room_manager = RoomManager()