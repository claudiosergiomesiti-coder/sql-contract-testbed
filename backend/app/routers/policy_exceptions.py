from fastapi import APIRouter
 
from app.services.policy_exception_service import get_policy_exceptions
 
 
router = APIRouter(
    prefix="/policy-exceptions",
    tags=["policy-exceptions"]
)
 
 
@router.get("/")
def policy_exceptions():
    return get_policy_exceptions()