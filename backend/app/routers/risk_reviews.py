from fastapi import APIRouter
 
from app.services.risk_review_service import get_risk_reviews
 
 
router = APIRouter(
    prefix="/risk-reviews",
    tags=["risk-reviews"]
)
 
 
@router.get("/")
def risk_reviews():
    return get_risk_reviews()