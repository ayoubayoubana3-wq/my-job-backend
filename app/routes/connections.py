from fastapi import APIRouter, HTTPException
from app.schemas import ConnectionCreate, ConnectionUpdate, ConnectionResponse
from app.services import ConnectionService
from typing import List

router = APIRouter(prefix="/api/connections", tags=["Connections"])

@router.post("/", response_model=ConnectionResponse)
async def send_connection_request(sender_id: str, connection_data: ConnectionCreate):
    """Send a connection/friend request"""
    try:
        connection = await ConnectionService.send_connection_request(sender_id, connection_data.receiver_id)
        
        return ConnectionResponse(
            connection_id=connection.connection_id,
            sender_id=connection.sender_id,
            receiver_id=connection.receiver_id,
            status=connection.status,
            created_at=connection.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/pending/{user_id}", response_model=List[ConnectionResponse])
async def get_pending_requests(user_id: str):
    """Get pending connection requests for a user"""
    try:
        connections = await ConnectionService.get_pending_requests(user_id)
        
        return [
            ConnectionResponse(
                connection_id=conn.connection_id,
                sender_id=conn.sender_id,
                receiver_id=conn.receiver_id,
                status=conn.status,
                created_at=conn.created_at,
            )
            for conn in connections
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.put("/{connection_id}", response_model=ConnectionResponse)
async def update_connection(connection_id: str, connection_data: ConnectionUpdate):
    """Accept or reject a connection request"""
    try:
        connection = await ConnectionService.update_connection(connection_id, connection_data.status)
        
        if not connection:
            raise HTTPException(status_code=404, detail="Connection not found")
        
        return ConnectionResponse(
            connection_id=connection.connection_id,
            sender_id=connection.sender_id,
            receiver_id=connection.receiver_id,
            status=connection.status,
            created_at=connection.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=List[ConnectionResponse])
async def get_connections(user_id: str):
    """Get all accepted connections for a user"""
    try:
        connections = await ConnectionService.get_connections(user_id)
        
        return [
            ConnectionResponse(
                connection_id=conn.connection_id,
                sender_id=conn.sender_id,
                receiver_id=conn.receiver_id,
                status=conn.status,
                created_at=conn.created_at,
            )
            for conn in connections
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
