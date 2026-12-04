from fastapi import APIRouter
 
from app.services.readiness_review_service import get_readiness_reviews
 
 
router = APIRouter(
    prefix="/readiness-reviews",
    tags=["readiness-reviews"]
)
 
 
@router.get("/")
def readiness_reviews():
    return get_readiness_reviews()
 