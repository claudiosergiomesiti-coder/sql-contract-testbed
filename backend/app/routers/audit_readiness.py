from fastapi import APIRouter
 
from app.services.audit_readiness_service import get_audit_readiness
 
 
router = APIRouter(
    prefix="/audit-readiness",
    tags=["audit-readiness"]
)
 
 
@router.get("/")
def audit_readiness():
    return get_audit_readiness()