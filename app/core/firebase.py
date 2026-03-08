import firebase_admin
from firebase_admin import credentials, firestore, auth, storage
from typing import Optional
from .config import settings
import os

# Firebase initialization
_db: Optional[firestore.client] = None
_auth = None
_storage = None

def initialize_firebase():
    """Initialize Firebase admin SDK"""
    global _db, _auth, _storage
    
    try:
        if not firebase_admin._apps:
            # Try to load from credentials file
            cred_path = settings.firebase_credentials_path
            if os.path.exists(cred_path):
                cred = credentials.Certificate(cred_path)
                firebase_admin.initialize_app(cred)
            else:
                # Try to use default credentials
                firebase_admin.initialize_app()
        
        _db = firestore.client()
        _auth = auth
        _storage = storage
        print("Firebase initialized successfully")
    except Exception as e:
        print(f"Error initializing Firebase: {e}")
        raise

def get_db() -> firestore.client:
    """Get Firestore database instance"""
    if _db is None:
        initialize_firebase()
    return _db

def get_auth():
    """Get Firebase Auth instance"""
    if _auth is None:
        initialize_firebase()
    return _auth

def get_storage():
    """Get Firebase Storage instance"""
    if _storage is None:
        initialize_firebase()
    return _storage
