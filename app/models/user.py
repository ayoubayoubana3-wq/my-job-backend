from typing import Optional, List
from datetime import datetime

class User:
    """Base User model"""
    
    def __init__(
        self,
        uid: str,
        email: str,
        full_name: str,
        phone: str,
        role: str,  # 'worker' or 'client'
        profile_image_url: Optional[str] = None,
        bio: Optional[str] = None,
        location: Optional[str] = None,
        rating: float = 0.0,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        **kwargs
    ):
        self.uid = uid
        self.email = email
        self.full_name = full_name
        self.phone = phone
        self.role = role
        self.profile_image_url = profile_image_url
        self.bio = bio
        self.location = location
        self.rating = rating
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self):
        return {
            "uid": self.uid,
            "email": self.email,
            "full_name": self.full_name,
            "phone": self.phone,
            "role": self.role,
            "profile_image_url": self.profile_image_url,
            "bio": self.bio,
            "location": self.location,
            "rating": self.rating,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class Worker(User):
    """Worker model - service provider"""
    
    def __init__(
        self,
        uid: str,
        email: str,
        full_name: str,
        phone: str,
        skills: Optional[List[str]] = None,
        portfolio_items: Optional[List[dict]] = None,
        certificates: Optional[List[dict]] = None,
        hourly_rate: Optional[float] = None,
        availability_status: str = "available",
        total_jobs_completed: int = 0,
        **kwargs
    ):
        super().__init__(uid, email, full_name, phone, "worker", **kwargs)
        self.skills = skills or []
        self.portfolio_items = portfolio_items or []
        self.certificates = certificates or []
        self.hourly_rate = hourly_rate
        self.availability_status = availability_status
        self.total_jobs_completed = total_jobs_completed

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "skills": self.skills,
            "portfolio_items": self.portfolio_items,
            "certificates": self.certificates,
            "hourly_rate": self.hourly_rate,
            "availability_status": self.availability_status,
            "total_jobs_completed": self.total_jobs_completed,
        })
        return data


class Client(User):
    """Client model - service requester"""
    
    def __init__(
        self,
        uid: str,
        email: str,
        full_name: str,
        phone: str,
        company_name: Optional[str] = None,
        business_type: Optional[str] = None,
        total_jobs_posted: int = 0,
        verified: bool = False,
        **kwargs
    ):
        super().__init__(uid, email, full_name, phone, "client", **kwargs)
        self.company_name = company_name
        self.business_type = business_type
        self.total_jobs_posted = total_jobs_posted
        self.verified = verified

    def to_dict(self):
        data = super().to_dict()
        data.update({
            "company_name": self.company_name,
            "business_type": self.business_type,
            "total_jobs_posted": self.total_jobs_posted,
            "verified": self.verified,
        })
        return data
