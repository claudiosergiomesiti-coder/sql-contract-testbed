from fastapi import APIRouter
 
from app.services.risk_owner_service import get_risk_owners
 
 
router = APIRouter(
    prefix="/risk-owners",
    tags=["risk-owners"]
)
 
 
@router.get("/")
def risk_owners():
    return get_risk_owners()