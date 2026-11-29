from fastapi import APIRouter
 
from app.services.permission_service import get_permissions
 
router = APIRouter(
    prefix="/permissions",
    tags=["permissions"]
)
 
 
@router.get("/")
def permissions():
    return get_permissions()