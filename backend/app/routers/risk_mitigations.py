from fastapi import APIRouter
 
from app.services.risk_mitigation_service import get_risk_mitigations
 
 
router = APIRouter(
    prefix="/risk-mitigations",
    tags=["risk-mitigations"]
)
 
 
@router.get("/")
def risk_mitigations():
    return get_risk_mitigations()