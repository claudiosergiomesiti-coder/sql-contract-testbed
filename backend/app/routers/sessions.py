from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.session import (
    PaginatedSessionsResponse
)
 
from app.services.session_service import (
    get_sessions
)
 
router = APIRouter(
    prefix="/sessions",
    tags=["sessions"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedSessionsResponse
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_sessions(
        page=page,
        size=size,
        search=search,
        sort=sort
    )
