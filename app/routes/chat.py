from fastapi import APIRouter, HTTPException
from app.schemas import MessageCreate, MessageResponse, ChatResponse
from app.services import ChatService
from typing import List

router = APIRouter(prefix="/api/chat", tags=["Chat"])

@router.post("/conversations", response_model=ChatResponse)
async def create_chat(participant_ids: List[str], job_id: str = None):
    """Create a new chat conversation"""
    try:
        if len(participant_ids) < 2:
            raise HTTPException(status_code=400, detail="At least 2 participants required")
        
        chat = await ChatService.create_chat(participant_ids, job_id)
        
        return ChatResponse(
            chat_id=chat.chat_id,
            participant_ids=chat.participant_ids,
            job_id=chat.job_id,
            last_message=chat.last_message,
            last_message_timestamp=chat.last_message_timestamp,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/conversations/{user_id}", response_model=List[ChatResponse])
async def get_user_chats(user_id: str):
    """Get all chats for a user"""
    try:
        chats = await ChatService.get_chats_for_user(user_id)
        
        return [
            ChatResponse(
                chat_id=chat.chat_id,
                participant_ids=chat.participant_ids,
                job_id=chat.job_id,
                last_message=chat.last_message,
                last_message_timestamp=chat.last_message_timestamp,
            )
            for chat in chats
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/{chat_id}/messages", response_model=MessageResponse)
async def send_message(chat_id: str, sender_id: str, message_data: MessageCreate):
    """Send a message in a chat"""
    try:
        message = await ChatService.send_message(
            chat_id,
            sender_id,
            message_data.content,
            message_data.attachment_url
        )
        
        return MessageResponse(
            message_id=message.message_id,
            chat_id=message.chat_id,
            sender_id=message.sender_id,
            content=message.content,
            created_at=message.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{chat_id}/messages", response_model=List[MessageResponse])
async def get_messages(chat_id: str, limit: int = 50):
    """Get message history for a chat"""
    try:
        messages = await ChatService.get_messages(chat_id, limit)
        
        return [
            MessageResponse(
                message_id=msg.message_id,
                chat_id=msg.chat_id,
                sender_id=msg.sender_id,
                content=msg.content,
                created_at=msg.created_at,
            )
            for msg in messages
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
