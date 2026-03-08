from typing import Optional
from datetime import datetime

class Connection:
    """Professional Connection/Friend request model"""
    
    def __init__(
        self,
        connection_id: str,
        sender_id: str,
        receiver_id: str,
        status: str = "pending",  # pending, accepted, rejected, blocked
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        **kwargs
    ):
        self.connection_id = connection_id
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.status = status
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self):
        return {
            "connection_id": self.connection_id,
            "sender_id": self.sender_id,
            "receiver_id": self.receiver_id,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
