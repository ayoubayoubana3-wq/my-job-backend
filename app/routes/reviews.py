from fastapi import APIRouter, HTTPException
from app.schemas import ReviewCreate, ReviewResponse
from app.services import ReviewService
from typing import List

router = APIRouter(prefix="/api/reviews", tags=["Reviews"])

@router.post("/", response_model=ReviewResponse)
async def create_review(review_data: ReviewCreate):
    """Create a review for a user"""
    try:
        if not (1 <= review_data.rating <= 5):
            raise HTTPException(status_code=400, detail="Rating must be between 1 and 5")
        
        review = await ReviewService.create_review(
            review_data.job_id,
            review_data.reviewer_id,
            review_data.reviewee_id,
            review_data.rating,
            review_data.comment,
        )
        
        return ReviewResponse(
            review_id=review.review_id,
            job_id=review.job_id,
            reviewer_id=review.reviewer_id,
            reviewee_id=review.reviewee_id,
            rating=review.rating,
            comment=review.comment,
            created_at=review.created_at,
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}", response_model=List[ReviewResponse])
async def get_user_reviews(user_id: str):
    """Get all reviews for a user"""
    try:
        reviews = await ReviewService.get_user_reviews(user_id)
        
        return [
            ReviewResponse(
                review_id=review.review_id,
                job_id=review.job_id,
                reviewer_id=review.reviewer_id,
                reviewee_id=review.reviewee_id,
                rating=review.rating,
                comment=review.comment,
                created_at=review.created_at,
            )
            for review in reviews
        ]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{user_id}/rating")
async def get_user_rating(user_id: str):
    """Get average rating for a user"""
    try:
        average_rating = await ReviewService.get_average_rating(user_id)
        return {"user_id": user_id, "average_rating": average_rating}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
