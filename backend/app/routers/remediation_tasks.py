from fastapi import APIRouter
 
from app.services.remediation_task_service import get_remediation_tasks
 
 
router = APIRouter(
    prefix="/remediation-tasks",
    tags=["remediation-tasks"]
)
 
 
@router.get("/")
def remediation_tasks():
    return get_remediation_tasks()