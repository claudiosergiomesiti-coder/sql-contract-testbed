from fastapi import APIRouter
 
from app.services.session_service import get_sessions
 
 
router = APIRouter(
    prefix="/sessions",
    tags=["sessions"]
)
 
 
@router.get("/")
def sessions():
    return get_sessions()