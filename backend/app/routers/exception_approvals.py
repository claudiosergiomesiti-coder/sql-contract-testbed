from fastapi import APIRouter
 
from app.services.exception_approval_service import (
    get_exception_approvals
)
 
 
router = APIRouter(
    prefix="/exception-approvals",
    tags=["exception-approvals"]
)
 
 
@router.get("/")
def exception_approvals():
    return get_exception_approvals()