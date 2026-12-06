from pydantic import BaseModel
 
 
class PaginatedResponse(BaseModel):
 
    page: int
 
    size: int
 
    total: int
 
    items: list