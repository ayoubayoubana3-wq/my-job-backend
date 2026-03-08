from app.core.firebase import get_db
from app.models.chat import Chat, Message
from typing import Optional, List
from datetime import datetime
import uuid

class ChatService:
    """Service for chat operations"""
    
    @staticmethod
    async def create_chat(participant_ids: List[str], job_id: Optional[str] = None) -> Chat:
        """Create a new chat conversation"""
        db = get_db()
        
        chat_id = str(uuid.uuid4())
        chat_data = {
            "chat_id": chat_id,
            "participant_ids": participant_ids,
            "job_id": job_id,
            "last_message": None,
            "last_message_timestamp": None,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        
        db.collection("chats").document(chat_id).set(chat_data)
        return Chat(**chat_data)
    
    @staticmethod
    async def get_chats_for_user(user_id: str) -> List[Chat]:
        """Get all chats for a user"""
        db = get_db()
        docs = db.collection("chats").where("participant_ids", "array-contains", user_id).stream()
        return [Chat(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def send_message(chat_id: str, sender_id: str, content: str, attachment_url: Optional[str] = None) -> Message:
        """Send a message in a chat"""
        db = get_db()
        
        message_id = str(uuid.uuid4())
        message_data = {
            "message_id": message_id,
            "chat_id": chat_id,
            "sender_id": sender_id,
            "content": content,
            "attachment_url": attachment_url,
            "read": False,
            "created_at": datetime.utcnow(),
        }
        
        db.collection("messages").document(message_id).set(message_data)
        
        # Update chat's last message
        db.collection("chats").document(chat_id).update({
            "last_message": content,
            "last_message_timestamp": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        })
        
        return Message(**message_data)
    
    @staticmethod
    async def get_messages(chat_id: str, limit: int = 50) -> List[Message]:
        """Get message history for a chat"""
        db = get_db()
        docs = db.collection("messages").where("chat_id", "==", chat_id).order_by("created_at").limit(limit).stream()
        return [Message(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def mark_as_read(message_id: str) -> bool:
        """Mark message as read"""
        db = get_db()
        db.collection("messages").document(message_id).update({"read": True})
        return True
