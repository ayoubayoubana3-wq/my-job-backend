from typing import Optional, List
from datetime import datetime

class Job:
    """Job posting model"""
    
    def __init__(
        self,
        job_id: str,
        client_id: str,
        title: str,
        description: str,
        category: str,
        budget: float,
        location: str,
        status: str = "open",  # open, closed, in_progress, completed, cancelled
        required_skills: Optional[List[str]] = None,
        duration_estimate: Optional[str] = None,
        images: Optional[List[str]] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        deadline: Optional[datetime] = None,
        **kwargs
    ):
        self.job_id = job_id
        self.client_id = client_id
        self.title = title
        self.description = description
        self.category = category
        self.budget = budget
        self.location = location
        self.status = status
        self.required_skills = required_skills or []
        self.duration_estimate = duration_estimate
        self.images = images or []
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.deadline = deadline

    def to_dict(self):
        return {
            "job_id": self.job_id,
            "client_id": self.client_id,
            "title": self.title,
            "description": self.description,
            "category": self.category,
            "budget": self.budget,
            "location": self.location,
            "status": self.status,
            "required_skills": self.required_skills,
            "duration_estimate": self.duration_estimate,
            "images": self.images,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
            "deadline": self.deadline,
        }


class JobApplication:
    """Job application/bid model"""
    
    def __init__(
        self,
        application_id: str,
        job_id: str,
        worker_id: str,
        bid_amount: float,
        proposal: str,
        status: str = "pending",  # pending, accepted, rejected
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        **kwargs
    ):
        self.application_id = application_id
        self.job_id = job_id
        self.worker_id = worker_id
        self.bid_amount = bid_amount
        self.proposal = proposal
        self.status = status
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self):
        return {
            "application_id": self.application_id,
            "job_id": self.job_id,
            "worker_id": self.worker_id,
            "bid_amount": self.bid_amount,
            "proposal": self.proposal,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
