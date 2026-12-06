from fastapi import APIRouter
from fastapi import HTTPException
 
from app.schemas.asset import (
    AssetCreate,
    AssetResponse,
    AssetUpdate
)
 
router = APIRouter(
    prefix="/assets",
    tags=["assets"]
)