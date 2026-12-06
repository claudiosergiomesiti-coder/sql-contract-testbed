from fastapi import APIRouter
from fastapi import Depends
 
from app.common.pagination import pagination_params
 
router = APIRouter(
    prefix="/users",
    tags=["users"]
)
 
@router.get("/")
def get_all(
    params = Depends(pagination_params)
):
 
    return {
        "page": params["page"],
        "size": params["size"],
        "search": params["search"],
        "sort": params["sort"]
    }