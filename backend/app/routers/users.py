from fastapi import APIRouter
from fastapi import HTTPException
from fastapi import Query
 
from app.schemas.user import UserCreate
from app.schemas.user import UserResponse
from app.schemas.user import UserUpdate
 
from app.services.user_service import create_user
from app.services.user_service import delete_user
from app.services.user_service import get_user_by_id
from app.services.user_service import get_users
from app.services.user_service import update_user
from app.schemas.user import PaginatedUsersResponse

 
router = APIRouter(
    prefix="/users",
    tags=["users"]
)
 


@router.get(
    "/",
    response_model=PaginatedUsersResponse
 
)
def users(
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
    "/{user_id}",
    response_model=UserResponse
)
def user(user_id: int):
 
    result = get_user_by_id(user_id)
 
    if not result:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )
 
    return result
 
 
@router.post(
    "/"
)
def create(item: UserCreate):
 
    user_id = create_user(
        item.username,
        item.email,
        item.role_id
    )
 
    return {
        "id": user_id
    }
 
 
@router.put(
    "/{user_id}"
)
def update(
    user_id: int,
    item: UserUpdate
):
 
    update_user(
        user_id,
        item.username,
        item.email,
        item.role_id
    )
 
    return {
        "updated": True
    }
 
 
@router.delete(
    "/{user_id}"
)
def delete(user_id: int):
 
    delete_user(user_id)
 
    return {
        "deleted": True
    }