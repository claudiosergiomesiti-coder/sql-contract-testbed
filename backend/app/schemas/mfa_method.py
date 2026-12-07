from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class MfaMethodResponse(BaseModel):

    id: int
    user_id: int
    method_type: str
    is_enabled: bool
    created_at: datetime

    class Config:

        from_attributes = True


class PaginatedMfaMethodResponse(
    PaginationMetadata
):

    items: list[MfaMethodResponse]