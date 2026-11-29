from fastapi import APIRouter
 
router = APIRouter(
    prefix="/risk",
    tags=["risk"]
)
 
 
@router.get("/")
def get_risks():
    return {
        "message": "risk endpoint"
    }