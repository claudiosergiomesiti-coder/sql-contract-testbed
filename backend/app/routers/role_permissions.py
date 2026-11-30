from fastapi import APIRouter
 
from app.services.role_permission_service import get_role_permissions
 
 
router = APIRouter(
    prefix="/role-permissions",
    tags=["role-permissions"]
)
 
 
@router.get("/")
def role_permissions():
    return get_role_permissions()