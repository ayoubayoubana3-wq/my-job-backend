from typing import Optional
from datetime import datetime

class Review:
    """Review/Rating model"""
    
    def __init__(
        self,
        review_id: str,
        job_id: str,
        reviewer_id: str,
        reviewee_id: str,
        rating: float,  # 1-5 stars
        comment: str,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
        **kwargs
    ):
        self.review_id = review_id
        self.job_id = job_id
        self.reviewer_id = reviewer_id
        self.reviewee_id = reviewee_id
        self.rating = rating
        self.comment = comment
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()

    def to_dict(self):
        return {
            "review_id": self.review_id,
            "job_id": self.job_id,
            "reviewer_id": self.reviewer_id,
            "reviewee_id": self.reviewee_id,
            "rating": self.rating,
            "comment": self.comment,
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }
