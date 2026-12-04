from fastapi import APIRouter
 
from app.services.remediation_plan_service import get_remediation_plans
 
 
router = APIRouter(
    prefix="/remediation-plans",
    tags=["remediation-plans"]
)
 
 
@router.get("/")
def remediation_plans():
    return get_remediation_plans()