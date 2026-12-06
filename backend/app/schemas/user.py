from datetime import datetime
 
from pydantic import BaseModel
 
 
class UserResponse(BaseModel):
 
    id: int
    username: str
    email: str
    role_id: int
    created_at: datetime
 
    class Config:
 
        from_attributes = True
 
 
class UserCreate(BaseModel):
 
    username: str
    email: str
    role_id: int
 
 
class UserUpdate(BaseModel):
 
    username: str | None = None
    email: str | None = None
    role_id: int | None = None