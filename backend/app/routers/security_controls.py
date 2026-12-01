from fastapi import APIRouter
 
from app.services.security_control_service import get_security_controls
 
 
router = APIRouter(
    prefix="/security-controls",
    tags=["security-controls"]
)
 
 
@router.get("/")
def security_controls():
    return get_security_controls()