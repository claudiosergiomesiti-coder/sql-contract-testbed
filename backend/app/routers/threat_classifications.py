from fastapi import APIRouter
 
from app.services.threat_classification_service import (
    get_threat_classifications
)
 
 
router = APIRouter(
    prefix="/threat-classifications",
    tags=["threat-classifications"]
)
 
 
@router.get("/")
def threat_classifications():
    return get_threat_classifications()