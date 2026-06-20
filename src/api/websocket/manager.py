from typing import Set, Dict
from fastapi import WebSocket


class WebSocketManager:
    def __init__(self):
        self.active_connections: Dict[str, Set[WebSocket]] = {}

    async def connect(self, session_id: str, websocket: WebSocket):
        await websocket.accept()
        if session_id not in self.active_connections:
            self.active_connections[session_id] = set()
        self.active_connections[session_id].add(websocket)

    async def disconnect(self, session_id: str, websocket: WebSocket):
        self.active_connections.get(session_id, set()).discard(websocket)

    async def broadcast(self, session_id: str, message: dict):
        for ws in self.active_connections.get(session_id, set()):
            try:
                await ws.send_json(message)
            except Exception:
                pass
