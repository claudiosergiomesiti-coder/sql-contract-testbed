from fastapi import APIRouter
 
from app.services.audit_event_service import get_audit_events
 
 
router = APIRouter(
    prefix="/audit-events",
    tags=["audit-events"]
)
 
 
@router.get("/")
def audit_events():
    return get_audit_events()