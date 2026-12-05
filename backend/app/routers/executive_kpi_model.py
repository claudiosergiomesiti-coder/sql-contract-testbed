from fastapi import APIRouter
 
from app.services.executive_kpi_model_service import (
    get_executive_kpi_models
)
 
 
router = APIRouter(
    prefix="/executive-kpi-model",
    tags=["executive-kpi-model"]
)
 
 
@router.get("/")
def executive_kpi_model():
    return get_executive_kpi_models()