from fastapi import APIRouter
 
from app.services.audit_finding_service import get_audit_findings
 
 
router = APIRouter(
    prefix="/audit-findings",
    tags=["audit-findings"]
)
 
 
@router.get("/")
def audit_findings():
    return get_audit_findings()