from pydantic import BaseModel
 
 
class PermissionResponse(BaseModel):
    id: int
    permission_name: str
 
    class Config:
        from_attributes = True