from pydantic import BaseModel
 
from app.schemas.pagination_base import PaginationMetadata
 
 
class CategoryResponse(BaseModel):
 
    id: int
 
    class Config:
 
        from_attributes = True
 
 
class PaginatedCategoryResponse(
    PaginationMetadata
):
 
    items: list[CategoryResponse]