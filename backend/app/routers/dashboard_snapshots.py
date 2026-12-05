from fastapi import APIRouter
 
from app.services.dashboard_snapshot_service import (
    get_dashboard_snapshots
)
 
 
router = APIRouter(
    prefix="/dashboard-snapshots",
    tags=["dashboard-snapshots"]
)
 
 
@router.get("/")
def dashboard_snapshots():
    return get_dashboard_snapshots()