from fastapi import APIRouter
 
from app.services.security_policy_service import get_security_policies
 
 
router = APIRouter(
    prefix="/security-policies",
    tags=["security-policies"]
)
 
 
@router.get("/")
def security_policies():
    return get_security_policies()