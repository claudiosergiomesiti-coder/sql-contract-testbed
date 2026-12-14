from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.user import (
    PaginatedUserResponse
)
 
from app.services.user_service import (
    get_users
)
 
router = APIRouter(
    prefix="/users",
    tags=["users"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedUserResponse
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_users(
        page=page,
        size=size,
        search=search,
        sort=sort
    )