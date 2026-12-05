from pydantic import BaseModel


class DeviceResponse(BaseModel):

    id: int
    device_name: str
    status: str

    class Config:
        from_attributes = True


class DeviceCreate(BaseModel):
    device_name: str
    status: str


class DeviceUpdate(BaseModel):
    device_name: str | None = None
    status: str | None = None