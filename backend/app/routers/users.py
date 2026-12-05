from fastapi import APIRouter
 
from app.schemas.user import UserResponse
from app.services.user_service import get_users
 
 
router = APIRouter(
    prefix="/users",
    tags=["users"]
)
 
 
@router.get(
    "/",
    response_model=list[UserResponse]
)
def users():
    return get_users()