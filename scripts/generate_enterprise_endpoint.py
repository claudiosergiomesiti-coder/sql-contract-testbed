from pathlib import Path
import sys
 
if len(sys.argv) != 3:
    print(
        "Uso: python generate_enterprise_endpoint.py Entity table_name"
    )
    sys.exit(1)
 
entity = sys.argv[1]
table_name = sys.argv[2]
 
entity_snake = entity.lower()
 
schema_content = f"""
from pydantic import BaseModel
 
from app.schemas.pagination_base import PaginationMetadata
 
 
class {entity}Response(BaseModel):
 
    id: int
 
    class Config:
 
        from_attributes = True
 
 
class Paginated{entity}Response(
    PaginationMetadata
):
 
    items: list[{entity}Response]
"""
 
router_content = f"""
from fastapi import APIRouter
from fastapi import Query
 
from app.schemas.{entity_snake} import (
    Paginated{entity}Response
)
 
from app.services.{entity_snake}_service import (
    get_{table_name}
)
 
router = APIRouter(
    prefix='/{table_name}',
    tags=['{table_name}']
)
 
 
@router.get(
    '/',
    response_model=Paginated{entity}Response
)
def get_all(
    page: int = Query(1, ge=1),
    size: int = Query(50, ge=1, le=100),
    search: str | None = None,
    sort: str = 'id'
):
 
    return get_{table_name}(
        page=page,
        size=size,
        search=search,
        sort=sort
    )
"""
 
service_content = f"""
from sqlalchemy import text
 
from app.database import engine
 
 
def get_{table_name}(
    page=1,
    size=50,
    search=None,
    sort='id'
):
 
    return {{
        'page': page,
        'size': size,
        'total': 0,
        'items': []
    }}
"""
 
Path(
    f"backend/app/schemas/{entity_snake}.py"
).write_text(
    schema_content.strip(),
    encoding="utf-8"
)
 
Path(
    f"backend/app/routers/{table_name}.py"
).write_text(
    router_content.strip(),
    encoding="utf-8"
)
 
Path(
    f"backend/app/services/{entity_snake}_service.py"
).write_text(
    service_content.strip(),
    encoding="utf-8"
)
 
print(
    f"Generated Enterprise Endpoint: {entity}"
)