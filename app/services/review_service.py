from app.core.firebase import get_db
from app.models.review import Review
from typing import Optional, List
from datetime import datetime
import uuid

class ReviewService:
    """Service for reviews and ratings"""
    
    @staticmethod
    async def create_review(job_id: str, reviewer_id: str, reviewee_id: str, rating: float, comment: str) -> Review:
        """Create a review for a user"""
        db = get_db()
        
        review_id = str(uuid.uuid4())
        review_data = {
            "review_id": review_id,
            "job_id": job_id,
            "reviewer_id": reviewer_id,
            "reviewee_id": reviewee_id,
            "rating": rating,
            "comment": comment,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
        }
        
        db.collection("reviews").document(review_id).set(review_data)
        return Review(**review_data)
    
    @staticmethod
    async def get_user_reviews(user_id: str) -> List[Review]:
        """Get all reviews for a user"""
        db = get_db()
        docs = db.collection("reviews").where("reviewee_id", "==", user_id).stream()
        return [Review(**doc.to_dict()) for doc in docs]
    
    @staticmethod
    async def get_average_rating(user_id: str) -> float:
        """Calculate average rating for a user"""
        db = get_db()
        docs = db.collection("reviews").where("reviewee_id", "==", user_id).stream()
        
        reviews = [Review(**doc.to_dict()) for doc in docs]
        if not reviews:
            return 0.0
        
        average = sum(review.rating for review in reviews) / len(reviews)
        return round(average, 1)
