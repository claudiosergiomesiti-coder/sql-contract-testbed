from fastapi import APIRouter
 
router = APIRouter(
    prefix="/audit",
    tags=["audit"]
)
 
 
@router.get("/")
def get_audit():
    return {
        "message": "audit endpoint"
    }