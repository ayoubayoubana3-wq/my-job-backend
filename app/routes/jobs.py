from fastapi import APIRouter, HTTPException, Query
from app.schemas import JobCreate, JobUpdate, JobResponse, JobApplicationCreate, JobApplicationResponse
from app.services import JobService, JobApplicationService
from typing import List

router = APIRouter(prefix="/api/jobs", tags=["Jobs"])

@router.post("/", response_model=JobResponse)
async def create_job(client_id: str, job_data: JobCreate):
    """Create a new job posting"""
    try:
        job_dict = job_data.dict()
        job = await JobService.create_job(client_id, job_dict)
        
        return JobResponse(
            job_id=job.job_id,
            client_id=job.client_id,
            title=job.title,
            description=job.description,
            category=job.category,
            budget=job.budget,
            location=job.location,
            status=job.status,
            required_skills=job.required_skills,
            created_at=job.created_at,
            updated_at=job.updated_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=List[JobResponse])
async def list_jobs(category: str = Query(None), location: str = Query(None), limit: int = Query(20)):
    """List available jobs with filters"""
    try:
        jobs = await JobService.list_jobs(category=category, location=location, limit=limit)
        
        return [
            JobResponse(
                job_id=job.job_id,
                client_id=job.client_id,
                title=job.title,
                description=job.description,
                category=job.category,
                budget=job.budget,
                location=job.location,
                status=job.status,
                required_skills=job.required_skills,
                created_at=job.created_at,
                updated_at=job.updated_at,
            )
            for job in jobs
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{job_id}", response_model=JobResponse)
async def get_job(job_id: str):
    """Get a specific job"""
    job = await JobService.get_job(job_id)
    
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    
    return JobResponse(
        job_id=job.job_id,
        client_id=job.client_id,
        title=job.title,
        description=job.description,
        category=job.category,
        budget=job.budget,
        location=job.location,
        status=job.status,
        required_skills=job.required_skills,
        created_at=job.created_at,
        updated_at=job.updated_at,
    )

@router.put("/{job_id}", response_model=JobResponse)
async def update_job(job_id: str, job_data: JobUpdate):
    """Update a job posting"""
    try:
        update_dict = job_data.dict(exclude_unset=True)
        job = await JobService.update_job(job_id, update_dict)
        
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        
        return JobResponse(
            job_id=job.job_id,
            client_id=job.client_id,
            title=job.title,
            description=job.description,
            category=job.category,
            budget=job.budget,
            location=job.location,
            status=job.status,
            required_skills=job.required_skills,
            created_at=job.created_at,
            updated_at=job.updated_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{job_id}")
async def delete_job(job_id: str):
    """Delete a job posting"""
    try:
        await JobService.delete_job(job_id)
        return {"message": "Job deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

# Job Applications/Bids
@router.post("/{job_id}/applications", response_model=JobApplicationResponse)
async def create_application(job_id: str, worker_id: str, app_data: JobApplicationCreate):
    """Submit a bid/application for a job"""
    try:
        app_dict = app_data.dict()
        application = await JobApplicationService.create_application(job_id, worker_id, app_dict)
        
        return JobApplicationResponse(
            application_id=application.application_id,
            job_id=application.job_id,
            worker_id=application.worker_id,
            bid_amount=application.bid_amount,
            proposal=application.proposal,
            status=application.status,
            created_at=application.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{job_id}/applications", response_model=List[JobApplicationResponse])
async def get_applications(job_id: str):
    """Get all applications for a job"""
    try:
        applications = await JobApplicationService.get_applications(job_id)
        
        return [
            JobApplicationResponse(
                application_id=app.application_id,
                job_id=app.job_id,
                worker_id=app.worker_id,
                bid_amount=app.bid_amount,
                proposal=app.proposal,
                status=app.status,
                created_at=app.created_at,
            )
            for app in applications
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
