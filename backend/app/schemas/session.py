from datetime import datetime
 
from pydantic import BaseModel
 
from app.schemas.pagination_base import PaginationMetadata
 
 
class SessionResponse(BaseModel):
 
    id: int
    user_id: int
    session_token: str
    created_at: datetime
    expires_at: datetime | None = None
 
    class Config:
 
        from_attributes = True
 
 
class SessionCreate(BaseModel):
 
    user_id: int
    session_token: str
 
 
class SessionUpdate(BaseModel):
 
    user_id: int | None = None
    session_token: str | None = None
 
 
class PaginatedSessionsResponse(
    PaginationMetadata
):
 
    items: list[SessionResponse]