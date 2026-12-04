from fastapi import APIRouter
 
from app.services.validation_approval_service import (
    get_validation_approvals
)
 
 
router = APIRouter(
    prefix="/validation-approvals",
    tags=["validation-approvals"]
)
 
 
@router.get("/")
def validation_approvals():
    return get_validation_approvals()