from fastapi import APIRouter
 
from app.services.access_review_campaign_service import (
    get_access_review_campaigns
)
 
 
router = APIRouter(
    prefix="/access-review-campaigns",
    tags=["access-review-campaigns"]
)
 
 
@router.get("/")
def access_review_campaigns():
    return get_access_review_campaigns()