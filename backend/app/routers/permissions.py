from fastapi import APIRouter
 
from app.schemas.permission import PermissionResponse
from app.services.permission_service import get_permissions
 
 
router = APIRouter(
    prefix="/permissions",
    tags=["permissions"]
)
 
 
@router.get(
    "/",
    response_model=list[PermissionResponse]
)
def permissions():
    return get_permissions()