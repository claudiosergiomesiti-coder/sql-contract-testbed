from fastapi import APIRouter
 
from app.services.control_test_service import get_control_tests
 
 
router = APIRouter(
    prefix="/control-tests",
    tags=["control-tests"]
)
 
 
@router.get("/")
def control_tests():
    return get_control_tests()