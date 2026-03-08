from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    """Application settings and configuration"""
    
    # API Settings
    api_title: str = "My Job API"
    api_version: str = "1.0.0"
    api_description: str = "Marketplace API for connecting service providers with clients"
    
    # Server Settings
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000
    
    # Firebase Settings
    firebase_credentials_path: str = "firebase-credentials.json"
    firebase_database_url: Optional[str] = None
    
    # JWT Settings
    secret_key: str = "your-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # CORS Settings
    cors_origins: list = [
        "http://localhost:3000",
        "http://localhost:8080",
        "*"
    ]
    
    class Config:
        env_file = ".env"

settings = Settings()
