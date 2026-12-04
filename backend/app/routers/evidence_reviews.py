from fastapi import APIRouter
 
from app.services.evidence_review_service import get_evidence_reviews
 
 
router = APIRouter(
    prefix="/evidence-reviews",
    tags=["evidence-reviews"]
)
 
 
@router.get("/")
def evidence_reviews():
    return get_evidence_reviews()
 