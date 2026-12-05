from fastapi import APIRouter
 
from app.services.sod_violation_service import get_sod_violations
 
 
router = APIRouter(
    prefix="/sod-violations",
    tags=["sod-violations"]
)
 
 
@router.get("/")
def sod_violations():
    return get_sod_violations()