from fastapi import APIRouter
 
from app.services.closure_validation_service import (
    get_closure_validations
)
 
 
router = APIRouter(
    prefix="/closure-validations",
    tags=["closure-validations"]
)
 
 
@router.get("/")
def closure_validations():
    return get_closure_validations()