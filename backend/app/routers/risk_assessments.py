from fastapi import APIRouter
 
from app.services.risk_assessment_service import get_risk_assessments
 
 
router = APIRouter(
    prefix="/risk-assessments",
    tags=["risk-assessments"]
)
 
 
@router.get("/")
def risk_assessments():
    return get_risk_assessments()