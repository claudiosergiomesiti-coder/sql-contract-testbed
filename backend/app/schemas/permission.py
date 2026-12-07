from datetime import datetime
 
from pydantic import BaseModel
 
from app.schemas.pagination_base import PaginationMetadata
 
 
class PermissionResponse(BaseModel):
 
    id: int
    name: str
    description: str | None = None
    created_at: datetime
 
    class Config:
 
        from_attributes = True
 
 
class PaginatedPermissionsResponse(
    PaginationMetadata
):
 
    items: list[PermissionResponse]