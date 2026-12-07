from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.mfa_method import (
    PaginatedMfaMethodResponse
)
 
from app.services.mfa_method_service import (
    get_mfa_methods
)
 
router = APIRouter(
    prefix="/mfa_methods",
    tags=["mfa_methods"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedMfaMethodResponse
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_mfa_methods(
        page=page,
        size=size,
        search=search,
        sort=sort
    )