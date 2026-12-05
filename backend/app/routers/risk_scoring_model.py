from fastapi import APIRouter
 
from app.services.risk_scoring_model_service import (
    get_risk_scoring_models
)
 
 
router = APIRouter(
    prefix="/risk-scoring-model",
    tags=["risk-scoring-model"]
)
 
 
@router.get("/")
def risk_scoring_model():
    return get_risk_scoring_models()