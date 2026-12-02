from fastapi import APIRouter
 
from app.services.control_effectiveness_service import (
    get_control_effectiveness
)
 
 
router = APIRouter(
    prefix="/control-effectiveness",
    tags=["control-effectiveness"]
)
 
 
@router.get("/")
def control_effectiveness():
    return get_control_effectiveness()