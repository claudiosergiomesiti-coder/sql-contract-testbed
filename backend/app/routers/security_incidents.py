from fastapi import APIRouter
 
from app.services.security_incident_service import get_security_incidents
 
 
router = APIRouter(
    prefix="/security-incidents",
    tags=["security-incidents"]
)
 
 
@router.get("/")
def security_incidents():
    return get_security_incidents()