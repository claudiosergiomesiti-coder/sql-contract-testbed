from fastapi import APIRouter
 
from app.services.audit_evidence_service import get_audit_evidence
 
 
router = APIRouter(
    prefix="/audit-evidence",
    tags=["audit-evidence"]
)
 
 
@router.get("/")
def audit_evidence():
    return get_audit_evidence()