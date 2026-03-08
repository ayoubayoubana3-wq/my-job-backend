from typing import Optional
from datetime import datetime

class Message:
    """ChatMessage model"""
    
    def __init__(
        self,
        message_id: str,
        chat_id: str,
        sender_id: str,
        content: str,
        attachment_url: Optional[str] = None,
        read: bool = False,
        created_at: Optional[datetime] = None,
        **kwargs
    ):
        self.message_id = message_id
        self.chat_id = chat_id
        self.sender_id = sender_id
        self.content = content
        self.attachment_url = attachment_url
        self.read = read
        self.created_at = created_at or datetime.utcnow()

    def to_dict(self):
        return {
            "message_id": self.message_id,
            "chat_id": self.chat_id,
            "sender_id": self.sender_id,
            "content": self.content,
            "attachment_url": self.attachment_url,
            "read": self.read,
            "created_at": self.created_at,
        }


class Chat:
    """Chat conversation model"""
    
    def __init__(
        self,
        chat_id: str,
        participant_ids: list,
        job_id: Optional[str] = None,
        last_message: Optional[str] = None,
        last_message_timestamp: Optional[datetime] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        **kwargs
    ):
        self.chat_id = chat_id
        self.participant_ids = participant_ids
        self.job_id = job_id
        self.last_message = last_message
        self.last_message_timestamp = last_message_timestamp
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self):
        return {
            "chat_id": self.chat_id,
            "participant_ids": self.participant_ids,
            "job_id": self.job_id,
            "last_message": self.last_message,
            "last_message_timestamp": self.last_message_timestamp,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
