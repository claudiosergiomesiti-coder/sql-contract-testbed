from fastapi import APIRouter
 
from app.services.role_service import get_roles
 
router = APIRouter(
    prefix="/roles",
    tags=["roles"]
)
 
 
@router.get("/")
def roles():
    return get_roles()