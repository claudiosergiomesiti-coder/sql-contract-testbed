from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.category import (
    PaginatedCategoryResponse
)
 
from app.services.category_service import (
    get_categories
)
 
router = APIRouter(
    prefix='/categories',
    tags=['categories']
)
 
 
@router.get(
    '/',
    response_model=PaginatedCategoryResponse
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = 'id'
):
 
    return get_categories(
        page=page,
        size=size,
        search=search,
        sort=sort
    )