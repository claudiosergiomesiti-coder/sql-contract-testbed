from fastapi import APIRouter
 
from app.services.remediation_closure_service import (
    get_remediation_closures
)
 
 
router = APIRouter(
    prefix="/remediation-closures",
    tags=["remediation-closures"]
)
 
 
@router.get("/")
def remediation_closures():
    return get_remediation_closures()