from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class CarrierResponse(BaseModel):

    id: int
    name: str
    contact_email: str


class CarrierCreate(BaseModel):

    name: str
    contact_email: str


class CarrierUpdate(BaseModel):

    name: str | None = None
    contact_email: str | None = None

    class Config:

        from_attributes = True


class PaginatedCarrierResponse(
    PaginationMetadata
):

    items: list[CarrierResponse]