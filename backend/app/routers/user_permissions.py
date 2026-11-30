from fastapi import APIRouter
 
from app.services.user_permission_service import get_user_permissions
 
 
router = APIRouter(
    prefix="/user-permissions",
    tags=["user-permissions"]
)
 
 
@router.get("/")
def user_permissions():
    return get_user_permissions()