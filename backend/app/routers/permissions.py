from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.permission import (
    PaginatedPermissionsResponse
)
 
from app.services.permission_service import (
    get_permissions
)
 
router = APIRouter(
    prefix="/permissions",
    tags=["permissions"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedPermissionsResponse
)
def permissions(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_permissions(
        page=page,
        size=size,
        search=search,
        sort=sort
    )