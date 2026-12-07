from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.role import (
    PaginatedRolesResponse
)
 
from app.services.role_service import (
    get_roles
)
 
router = APIRouter(
    prefix="/roles",
    tags=["roles"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedRolesResponse
)
def roles(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_roles(
        page=page,
        size=size,
        search=search,
        sort=sort
    )