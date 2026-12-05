from fastapi import APIRouter
 
from app.services.access_review_item_service import (
    get_access_review_items
)
 
 
router = APIRouter(
    prefix="/access-review-items",
    tags=["access-review-items"]
)
 
 
@router.get("/")
def access_review_items():
    return get_access_review_items()