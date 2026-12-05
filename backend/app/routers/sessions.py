from fastapi import APIRouter
 
from app.schemas.session import (
    SessionResponse,
    SessionCreate,
    SessionUpdate
)
 
router = APIRouter(
    prefix="/sessions",
    tags=["sessions"]
)
 
 
@router.get(
    "/",
    response_model=list[SessionResponse]
)
def get_all():
    return []
 
 
@router.get(
    "/{item_id}",
    response_model=SessionResponse
)
def get_by_id(item_id: int):
    return {}
 
 
@router.post(
    "/",
    response_model=SessionResponse
)
def create(item: SessionCreate):
    return item
 
 
@router.put(
    "/{item_id}",
    response_model=SessionResponse
)
def update(
    item_id: int,
    item: SessionUpdate
):
    return item
 
 
@router.delete(
    "/{item_id}"
)
def delete(item_id: int):
    return {
        "deleted": True,
        "id": item_id
    }
