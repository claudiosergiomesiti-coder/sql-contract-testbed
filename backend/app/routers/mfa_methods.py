from fastapi import APIRouter
 
from app.services.mfa_method_service import get_mfa_methods
 
 
router = APIRouter(
    prefix="/mfa-methods",
    tags=["mfa-methods"]
)
 
 
@router.get("/")
def mfa_methods():
    return get_mfa_methods()