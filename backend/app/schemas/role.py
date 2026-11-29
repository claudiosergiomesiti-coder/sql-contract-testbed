from pydantic import BaseModel
 
 
class RoleResponse(BaseModel):
    id: int
    role_name: str
 
    class Config:
        from_attributes = True