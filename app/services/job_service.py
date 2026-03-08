from app.core.firebase import get_db
from app.models.job import Job, JobApplication
from typing import Optional, List
from datetime import datetime
import uuid

class JobService:
    """Service for job operations"""
    
    @staticmethod
    async def create_job(client_id: str, job_data: dict) -> Job:
        """Create a new job posting"""
        db = get_db()
        
        job_id = str(uuid.uuid4())
        job_data["job_id"] = job_id
        job_data["client_id"] = client_id
        job_data["status"] = "open"
        job_data["created_at"] = datetime.utcnow()
        job_data["updated_at"] = datetime.utcnow()
        
        db.collection("jobs").document(job_id).set(job_data)
        return Job(**job_data)
    
    @staticmethod
    async def get_job(job_id: str) -> Optional[Job]:
        """Get job by ID"""
        db = get_db()
        doc = db.collection("jobs").document(job_id).get()
        
        if doc.exists:
            return Job(**doc.to_dict())
        return None
    
    @staticmethod
    async def list_jobs(category: Optional[str] = None, location: Optional[str] = None, limit: int = 20) -> List[Job]:
        """List jobs with filters"""
        db = get_db()
        query = db.collection("jobs").where("status", "==", "open")
        
        if category:
            query = query.where("category", "==", category)
        
        if location:
            query = query.where("location", "==", location)
        
        docs = query.limit(limit).stream()
        return [Job(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def update_job(job_id: str, job_data: dict) -> Optional[Job]:
        """Update job posting"""
        db = get_db()
        
        job_data["updated_at"] = datetime.utcnow()
        db.collection("jobs").document(job_id).update(job_data)
        
        doc = db.collection("jobs").document(job_id).get()
        if doc.exists:
            return Job(**doc.to_dict())
        return None
    
    @staticmethod
    async def delete_job(job_id: str) -> bool:
        """Delete job posting"""
        db = get_db()
        db.collection("jobs").document(job_id).delete()
        return True


class JobApplicationService:
    """Service for job application/bidding"""
    
    @staticmethod
    async def create_application(job_id: str, worker_id: str, app_data: dict) -> JobApplication:
        """Create a job application/bid"""
        db = get_db()
        
        app_id = str(uuid.uuid4())
        app_data["application_id"] = app_id
        app_data["job_id"] = job_id
        app_data["worker_id"] = worker_id
        app_data["status"] = "pending"
        app_data["created_at"] = datetime.utcnow()
        app_data["updated_at"] = datetime.utcnow()
        
        db.collection("job_applications").document(app_id).set(app_data)
        return JobApplication(**app_data)
    
    @staticmethod
    async def get_applications(job_id: str) -> List[JobApplication]:
        """Get all applications for a job"""
        db = get_db()
        docs = db.collection("job_applications").where("job_id", "==", job_id).stream()
        return [JobApplication(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def update_application(app_id: str, status: str) -> Optional[JobApplication]:
        """Update application status"""
        db = get_db()
        
        update_data = {"status": status, "updated_at": datetime.utcnow()}
        db.collection("job_applications").document(app_id).update(update_data)
        
        doc = db.collection("job_applications").document(app_id).get()
        if doc.exists:
            return JobApplication(**doc.to_dict())
        return None
    
    @staticmethod
    async def get_worker_applications(worker_id: str) -> List[JobApplication]:
        """Get all applications from a worker"""
        db = get_db()
        docs = db.collection("job_applications").where("worker_id", "==", worker_id).stream()
        return [JobApplication(**doc.to_dict()) for doc in docs]
