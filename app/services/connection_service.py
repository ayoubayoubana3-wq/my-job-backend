from app.core.firebase import get_db
from app.models.connection import Connection
from typing import Optional, List
from datetime import datetime
import uuid

class ConnectionService:
    """Service for professional connections/friend requests"""
    
    @staticmethod
    async def send_connection_request(sender_id: str, receiver_id: str) -> Connection:
        """Send a connection request"""
        db = get_db()
        
        connection_id = str(uuid.uuid4())
        connection_data = {
            "connection_id": connection_id,
            "sender_id": sender_id,
            "receiver_id": receiver_id,
            "status": "pending",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        
        db.collection("connections").document(connection_id).set(connection_data)
        return Connection(**connection_data)
    
    @staticmethod
    async def get_pending_requests(user_id: str) -> List[Connection]:
        """Get pending connection requests for a user"""
        db = get_db()
        docs = db.collection("connections").where("receiver_id", "==", user_id).where("status", "==", "pending").stream()
        return [Connection(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def update_connection(connection_id: str, status: str) -> Optional[Connection]:
        """Accept or reject a connection request"""
        db = get_db()
        
        update_data = {"status": status, "updated_at": datetime.utcnow()}
        db.collection("connections").document(connection_id).update(update_data)
        
        doc = db.collection("connections").document(connection_id).get()
        if doc.exists:
            return Connection(**doc.to_dict())
        return None
    
    @staticmethod
    async def get_connections(user_id: str) -> List[Connection]:
        """Get all accepted connections for a user"""
        db = get_db()
        docs = db.collection("connections").where("status", "==", "accepted").stream()
        
        results = []
        for doc in docs:
            data = doc.to_dict()
            if data["sender_id"] == user_id or data["receiver_id"] == user_id:
                results.append(Connection(**data))
        
        return results
