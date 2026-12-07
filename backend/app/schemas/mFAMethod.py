from datetime import datetime

from pydantic import BaseModel

from app.schemas.pagination_base import PaginationMetadata


class MFAMethodResponse(BaseModel):

    id: int
    user_id: int
    method_type: str
    is_enabled: bool
    created_at: datetime

    class Config:

        from_attributes = True


class PaginatedMFAMethodResponse(
    PaginationMetadata
):

    items: list[MFAMethodResponse]