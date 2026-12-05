from fastapi import APIRouter
 
from app.services.sod_rule_service import get_sod_rules
 
 
router = APIRouter(
    prefix="/sod-rules",
    tags=["sod-rules"]
)
 
 
@router.get("/")
def sod_rules():
    return get_sod_rules()