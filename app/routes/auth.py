from fastapi import APIRouter, HTTPException, Depends, status
from app.schemas import UserRegister, UserLogin, UserProfile, UserUpdate, WorkerProfile, ClientProfile, Token
from app.services import UserService
from app.core.config import settings
from datetime import timedelta
import uuid

router = APIRouter(prefix="/api/auth", tags=["Authentication"])

@router.post("/register", response_model=UserProfile)
async def register(user_data: UserRegister):
    """Register a new user"""
    try:
        # In production, use Firebase Auth
        uid = str(uuid.uuid4())
        
        user_dict = {
            "email": user_data.email,
            "full_name": user_data.full_name,
            "phone": user_data.phone,
            "role": user_data.role,
            "bio": user_data.bio,
            "location": user_data.location,
            "rating": 0.0,
            "profile_image_url": None,
        }
        
        if user_data.role == "worker":
            user_dict.update({
                "skills": [],
                "portfolio_items": [],
                "hourly_rate": None,
                "availability_status": "available",
                "total_jobs_completed": 0,
            })
        else:
            user_dict.update({
                "company_name": None,
                "business_type": None,
                "total_jobs_posted": 0,
                "verified": False,
            })
        
        user = await UserService.create_user(uid, user_dict)
        
        return UserProfile(
            uid=user.uid,
            email=user.email,
            full_name=user.full_name,
            phone=user.phone,
            role=user.role,
            bio=user.bio,
            location=user.location,
            profile_image_url=user.profile_image_url,
            rating=user.rating,
            created_at=user.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/login", response_model=Token)
async def login(credentials: UserLogin):
    """Login user"""
    try:
        # In production, use Firebase Auth
        # This is a simplified example
        
        return Token(
            access_token="sample_token_" + credentials.email,
            token_type="bearer",
            expires_in=settings.access_token_expire_minutes * 60
        )
    except Exception as e:
        raise HTTPException(status_code=401, detail="Invalid credentials")

@router.get("/profile/{user_id}", response_model=UserProfile)
async def get_profile(user_id: str):
    """Get user profile"""
    user = await UserService.get_user(user_id)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    return UserProfile(
        uid=user.uid,
        email=user.email,
        full_name=user.full_name,
        phone=user.phone,
        role=user.role,
        bio=user.bio,
        location=user.location,
        profile_image_url=user.profile_image_url,
        rating=user.rating,
        created_at=user.created_at,
    )

@router.put("/profile/{user_id}", response_model=UserProfile)
async def update_profile(user_id: str, user_data: UserUpdate):
    """Update user profile"""
    try:
        update_dict = user_data.dict(exclude_unset=True)
        user = await UserService.update_user(user_id, update_dict)
        
        if not user:
            raise HTTPException(status_code=404, detail="User not found")
        
        return UserProfile(
            uid=user.uid,
            email=user.email,
            full_name=user.full_name,
            phone=user.phone,
            role=user.role,
            bio=user.bio,
            location=user.location,
            profile_image_url=user.profile_image_url,
            rating=user.rating,
            created_at=user.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
