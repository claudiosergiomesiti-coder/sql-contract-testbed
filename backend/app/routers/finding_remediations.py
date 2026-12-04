from fastapi import APIRouter
 
from app.services.finding_remediation_service import (
    get_finding_remediations
)
 
 
router = APIRouter(
    prefix="/finding-remediations",
    tags=["finding-remediations"]
)
 
 
@router.get("/")
def finding_remediations():
    return get_finding_remediations()