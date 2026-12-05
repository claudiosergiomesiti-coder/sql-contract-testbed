from fastapi import APIRouter
 
from app.services.executive_metric_service import (
    get_executive_metrics
)
 
 
router = APIRouter(
    prefix="/executive-metrics",
    tags=["executive-metrics"]
)
 
 
@router.get("/")
def executive_metrics():
    return get_executive_metrics()