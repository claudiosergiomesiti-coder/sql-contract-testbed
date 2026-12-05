from pathlib import Path
import sys
 
if len(sys.argv) != 3:
    print(
        "Uso: python generate_crud_router.py User users"
    )
    sys.exit(1)
 
entity = sys.argv[1]
route = sys.argv[2]
 
schema_file = entity.lower()
 
content = f'''from fastapi import APIRouter
 
from app.schemas.{schema_file} import (
    {entity}Response,
    {entity}Create,
    {entity}Update
)
 
router = APIRouter(
    prefix="/{route}",
    tags=["{route}"]
)
 
 
@router.get(
    "/",
    response_model=list[{entity}Response]
)
def get_all():
    return []
 
 
@router.get(
    "/{{item_id}}",
    response_model={entity}Response
)
def get_by_id(item_id: int):
    return {{}}
 
 
@router.post(
    "/",
    response_model={entity}Response
)
def create(item: {entity}Create):
    return item
 
 
@router.put(
    "/{{item_id}}",
    response_model={entity}Response
)
def update(
    item_id: int,
    item: {entity}Update
):
    return item
 
 
@router.delete(
    "/{{item_id}}"
)
def delete(item_id: int):
    return {{
        "deleted": True,
        "id": item_id
    }}
'''
 
output_file = (
    Path("backend/app/routers")
    / f"{route}.py"
)
 
output_file.write_text(
    content,
    encoding="utf-8"
)
 
print(
    f"Generated: {output_file}"
)