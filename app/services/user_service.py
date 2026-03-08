from app.core.firebase import get_db
from app.models.user import User, Worker, Client
from typing import Optional
from datetime import datetime

class UserService:
    """Service for user operations"""
    
    @staticmethod
    async def create_user(uid: str, user_data: dict) -> User:
        """Create a new user"""
        db = get_db()
        
        role = user_data.get("role", "worker")
        
        user_data["uid"] = uid
        user_data["created_at"] = datetime.utcnow()
        user_data["updated_at"] = datetime.utcnow()
        
        # Store in Firestore
        if role == "worker":
            db.collection("workers").document(uid).set(user_data)
            return Worker(**user_data)
        else:
            db.collection("clients").document(uid).set(user_data)
            return Client(**user_data)
    
    @staticmethod
    async def get_user(uid: str) -> Optional[User]:
        """Get user by ID"""
        db = get_db()
        
        # Try worker first
        worker_doc = db.collection("workers").document(uid).get()
        if worker_doc.exists:
            return Worker(**worker_doc.to_dict())
        
        # Try client
        client_doc = db.collection("clients").document(uid).get()
        if client_doc.exists:
            return Client(**client_doc.to_dict())
        
        return None
    
    @staticmethod
    async def update_user(uid: str, user_data: dict) -> Optional[User]:
        """Update user information"""
        db = get_db()
        
        user_data["updated_at"] = datetime.utcnow()
        
        # Check which collection
        worker_doc = db.collection("workers").document(uid).get()
        if worker_doc.exists:
            db.collection("workers").document(uid).update(user_data)
            updated = db.collection("workers").document(uid).get()
            return Worker(**updated.to_dict())
        
        client_doc = db.collection("clients").document(uid).get()
        if client_doc.exists:
            db.collection("clients").document(uid).update(user_data)
            updated = db.collection("clients").document(uid).get()
            return Client(**updated.to_dict())
        
        return None
    
    @staticmethod
    async def search_users(query: str, role: Optional[str] = None, limit: int = 10):
        """Search users by name or skills"""
        db = get_db()
        results = []
        
        # Search in both collections
        for collection_name in ["workers", "clients"]:
            if role and collection_name != f"{role}s":
                continue
            
            docs = db.collection(collection_name).limit(limit).stream()
            for doc in docs:
                data = doc.to_dict()
                if query.lower() in data.get("full_name", "").lower():
                    results.append(data)
        
        return results
