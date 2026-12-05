from fastapi import APIRouter
 
from app.services.control_scoring_model_service import (
    get_control_scoring_models
)
 
 
router = APIRouter(
    prefix="/control-scoring-model",
    tags=["control-scoring-model"]
)
 
 
@router.get("/")
def control_scoring_model():
    return get_control_scoring_models()