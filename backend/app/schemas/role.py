from pydantic import BaseModel
 
from datetime import datetime
from pydantic import BaseModel


class RoleResponse(BaseModel):

    id: int
    name: str
    description: str | None = None
    created_at: datetime

    class Config:

        from_attributes = True
 
    class Config:
        from_attributes = True

from app.schemas.pagination_base import PaginationMetadata
 
 
class PaginatedRolesResponse(
    PaginationMetadata
):
 
    items: list[RoleResponse]
