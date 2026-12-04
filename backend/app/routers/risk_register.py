from fastapi import APIRouter
 
from app.services.risk_register_service import get_risk_register
 
 
router = APIRouter(
    prefix="/risk-register",
    tags=["risk-register"]
)
 
 
@router.get("/")
def risk_register():
    return get_risk_register()