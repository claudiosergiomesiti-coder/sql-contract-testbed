from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.carrier import (
    PaginatedCarrierResponse
)
 
from app.services.carrier_service import (
    get_carriers
)
 
router = APIRouter(
    prefix="/carriers",
    tags=["carriers"]
)
 
 
@router.get(
    "/",
    response_model=PaginatedCarrierResponse
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = "id"
):
 
    return get_carriers(
        page=page,
        size=size,
        search=search,
        sort=sort
    )