from fastapi import APIRouter
 
from app.services.exception_request_service import (
    get_exception_requests
)
 
 
router = APIRouter(
    prefix="/exception-requests",
    tags=["exception-requests"]
)
 
 
@router.get("/")
def exception_requests():
    return get_exception_requests()