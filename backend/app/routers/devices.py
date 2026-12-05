from fastapi import APIRouter

from app.schemas.device import (
    DeviceResponse,
    DeviceCreate,
    DeviceUpdate
)

from app.services.device_service import get_devices


router = APIRouter(
    prefix="/devices",
    tags=["devices"]
)

@router.get(
    "/",
    response_model=list[DeviceResponse]
)
def get_all():
    return get_devices()

@router.post(
    "/",
    response_model=DeviceResponse
)
def create(item: DeviceCreate):
    return item