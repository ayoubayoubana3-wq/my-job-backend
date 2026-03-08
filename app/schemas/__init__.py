from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

# User Schemas
class UserBase(BaseModel):
    email: EmailStr
    full_name: str
    phone: str
    bio: Optional[str] = None
    location: Optional[str] = None

class UserRegister(UserBase):
    password: str
    role: str = Field(..., description="'worker' or 'client'")

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserProfile(UserBase):
    uid: str
    role: str
    profile_image_url: Optional[str] = None
    rating: float = 0.0
    created_at: datetime

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    phone: Optional[str] = None
    bio: Optional[str] = None
    location: Optional[str] = None
    profile_image_url: Optional[str] = None

# Worker Schemas
class SkillInput(BaseModel):
    name: str
    proficiency_level: Optional[str] = "intermediate"  # beginner, intermediate, expert

class PortfolioItem(BaseModel):
    title: str
    description: str
    image_urls: List[str]
    completion_date: Optional[datetime] = None

class WorkerProfile(UserProfile):
    skills: List[str] = []
    portfolio_items: List[PortfolioItem] = []
    hourly_rate: Optional[float] = None
    availability_status: str = "available"
    total_jobs_completed: int = 0

class WorkerUpdate(UserUpdate):
    skills: Optional[List[str]] = None
    hourly_rate: Optional[float] = None
    availability_status: Optional[str] = None

# Client Schemas
class ClientProfile(UserProfile):
    company_name: Optional[str] = None
    business_type: Optional[str] = None
    total_jobs_posted: int = 0
    verified: bool = False

class ClientUpdate(UserUpdate):
    company_name: Optional[str] = None
    business_type: Optional[str] = None

# Job Schemas
class JobCreate(BaseModel):
    title: str
    description: str
    category: str
    budget: float
    location: str
    required_skills: Optional[List[str]] = []
    duration_estimate: Optional[str] = None
    deadline: Optional[datetime] = None

class JobUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    category: Optional[str] = None
    budget: Optional[float] = None
    location: Optional[str] = None
    required_skills: Optional[List[str]] = None
    status: Optional[str] = None

class JobResponse(BaseModel):
    job_id: str
    client_id: str
    title: str
    description: str
    category: str
    budget: float
    location: str
    status: str
    required_skills: List[str]
    created_at: datetime
    updated_at: datetime

# Job Application Schemas
class JobApplicationCreate(BaseModel):
    job_id: str
    bid_amount: float
    proposal: str

class JobApplicationUpdate(BaseModel):
    status: str = Field(..., description="'accepted' or 'rejected'")

class JobApplicationResponse(BaseModel):
    application_id: str
    job_id: str
    worker_id: str
    bid_amount: float
    proposal: str
    status: str
    created_at: datetime

# Chat Schemas
class MessageCreate(BaseModel):
    content: str
    attachment_url: Optional[str] = None

class MessageResponse(BaseModel):
    message_id: str
    chat_id: str
    sender_id: str
    content: str
    created_at: datetime

class ChatResponse(BaseModel):
    chat_id: str
    participant_ids: List[str]
    job_id: Optional[str] = None
    last_message: Optional[str] = None
    last_message_timestamp: Optional[datetime] = None

# Review Schemas
class ReviewCreate(BaseModel):
    job_id: str
    reviewee_id: str
    rating: float = Field(..., ge=1, le=5)
    comment: str

class ReviewResponse(BaseModel):
    review_id: str
    job_id: str
    reviewer_id: str
    reviewee_id: str
    rating: float
    comment: str
    created_at: datetime

# Connection Schemas
class ConnectionCreate(BaseModel):
    receiver_id: str

class ConnectionUpdate(BaseModel):
    status: str = Field(..., description="'accepted', 'rejected', or 'blocked'")

class ConnectionResponse(BaseModel):
    connection_id: str
    sender_id: str
    receiver_id: str
    status: str
    created_at: datetime

# Auth Schemas
class Token(BaseModel):
    access_token: str
    token_type: str
    expires_in: int

class TokenData(BaseModel):
    uid: Optional[str] = None
