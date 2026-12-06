from pydantic import BaseModel
 
 
class SessionResponse(BaseModel):
 
    id: int
    session_token: str
    user_id: int
 
    class Config:
 
        from_attributes = True
 
 
class SessionCreate(BaseModel):
 
    session_token: str
    user_id: int
 
 
class SessionUpdate(BaseModel):
 
    session_token: str | None = None
    user_id: int | None = None