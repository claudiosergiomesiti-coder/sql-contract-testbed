from fastapi import APIRouter
 
from app.services.compliance_metric_service import get_compliance_metrics
 
 
router = APIRouter(
    prefix="/compliance-metrics",
    tags=["compliance-metrics"]
)
 
 
@router.get("/")
def compliance_metrics():
    return get_compliance_metrics()