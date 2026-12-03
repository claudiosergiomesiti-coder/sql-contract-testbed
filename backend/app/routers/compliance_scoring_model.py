from fastapi import APIRouter
 
from app.services.compliance_scoring_model_service import (
    get_compliance_scoring_models
)
 
 
router = APIRouter(
    prefix="/compliance-scoring-model",
    tags=["compliance-scoring-model"]
)
 
 
@router.get("/")
def compliance_scoring_model():
    return get_compliance_scoring_models()