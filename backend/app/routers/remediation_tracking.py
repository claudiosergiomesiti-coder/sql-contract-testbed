from fastapi import APIRouter
 
from app.services.remediation_tracking_service import (
    get_remediation_tracking
)
 
 
router = APIRouter(
    prefix="/remediation-tracking",
    tags=["remediation-tracking"]
)
 
 
@router.get("/")
def remediation_tracking():
    return get_remediation_tracking()
 