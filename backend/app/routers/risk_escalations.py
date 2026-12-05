from fastapi import APIRouter
 
from app.services.risk_escalation_service import get_risk_escalations
 
 
router = APIRouter(
    prefix="/risk-escalations",
    tags=["risk-escalations"]
)
 
 
@router.get("/")
def risk_escalations():
    return get_risk_escalations()