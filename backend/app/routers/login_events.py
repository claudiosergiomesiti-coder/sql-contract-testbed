from fastapi import APIRouter
 
from app.services.login_event_service import get_login_events
 
 
router = APIRouter(
    prefix="/login-events",
    tags=["login-events"]
)
 
 
@router.get("/")
def login_events():
    return get_login_events()
 