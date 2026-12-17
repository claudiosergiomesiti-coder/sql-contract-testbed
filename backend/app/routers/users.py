from fastapi import APIRouter
from fastapi import Query
from fastapi import HTTPException
 
from app.schemas.user import (
    UserResponse,
    PaginatedUserResponse
)
 
from app.services.user_service import (
    get_users,
    get_user_by_id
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
 
 
@router.get(
    "/{item_id}",
    response_model=UserResponse
)
def get_by_id(item_id: int):
 
    item = get_user_by_id(item_id)
 
    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )
 
    return item