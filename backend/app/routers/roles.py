from fastapi import APIRouter
from fastapi import Query
from fastapi import HTTPException
 
from app.schemas.role import (
    RoleResponse,
    PaginatedRoleResponse
)
 
from app.services.role_service import (
    get_roles,
    get_role_by_id
)
 
router = APIRouter(
    prefix="/roles",
    tags=["roles"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedRoleResponse
)
def get_all(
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
 
 
@router.get(
    "/{item_id}",
    response_model=RoleResponse
)
def get_by_id(item_id: int):
 
    item = get_role_by_id(item_id)
 
    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )
 
    return item