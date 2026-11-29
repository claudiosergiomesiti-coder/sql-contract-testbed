from fastapi import APIRouter
 
router = APIRouter(
    prefix="/compliance",
    tags=["compliance"]
)
 
 
@router.get("/")
def get_compliance():
    return {
        "message": "compliance endpoint"
    }