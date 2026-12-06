from fastapi import APIRouter
 
from app.services.incident_response_service import get_incident_responses
 
 
router = APIRouter(
    prefix="/incident-responses",
    tags=["incident-responses"]
)
 
 
@router.get("/")
def incident_responses():
    return get_incident_responses()
