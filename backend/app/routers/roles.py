from fastapi import APIRouter

from app.schemas.role import RoleResponse
from app.services.role_service import get_roles


router = APIRouter(
    prefix="/roles",
    tags=["roles"]
)


@router.get(
    "/",
    response_model=list[RoleResponse]
)
def roles():
    return get_roles()