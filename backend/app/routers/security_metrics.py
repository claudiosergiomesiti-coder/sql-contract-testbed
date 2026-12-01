from fastapi import APIRouter
 
from app.services.security_metric_service import get_security_metrics
 
 
router = APIRouter(
    prefix="/security-metrics",
    tags=["security-metrics"]
)
 
 
@router.get("/")
def security_metrics():
    return get_security_metrics()