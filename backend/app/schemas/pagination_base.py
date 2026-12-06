from pydantic import BaseModel
 
 
class PaginationMetadata(BaseModel):
 
    page: int
 
    size: int
 
    total: int