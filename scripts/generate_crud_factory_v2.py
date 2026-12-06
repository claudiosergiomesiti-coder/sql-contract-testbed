from pathlib import Path
import sys
 
if len(sys.argv) < 3:
    print(
        "Uso: python generate_crud_factory_v2.py Device device_name:str status:str"
    )
    sys.exit(1)
 
entity = sys.argv[1]
fields = sys.argv[2:]
 
entity_snake = entity.lower()
 
#
# schema
#
 
schema = []
 
schema.append("from pydantic import BaseModel")
schema.append("")
 
schema.append(
    f"class {entity}Response(BaseModel):"
)
schema.append("    id: int")
 
for field in fields:
    name, field_type = field.split(":")
    schema.append(
        f"    {name}: {field_type}"
    )
 
schema.append("")
schema.append("    class Config:")
schema.append("        from_attributes = True")
schema.append("")
 
schema.append(
    f"class {entity}Create(BaseModel):"
)
 
for field in fields:
    name, field_type = field.split(":")
    schema.append(
        f"    {name}: {field_type}"
    )
 
schema.append("")
 
schema.append(
    f"class {entity}Update(BaseModel):"
)
 
for field in fields:
    name, field_type = field.split(":")
    schema.append(
        f"    {name}: {field_type} | None = None"
    )
 
Path(
    f"backend/app/schemas/{entity_snake}.py"
).write_text(
    "\n".join(schema),
    encoding="utf-8"
)
 
#
# service template
#
 
service = f"""
from sqlalchemy import text
 
from app.database import engine
 
 
def get_{entity_snake}s():
    pass
 
 
def get_{entity_snake}_by_id(item_id):
    pass
 
 
def create_{entity_snake}():
    pass
 
 
def update_{entity_snake}():
    pass
 
 
def delete_{entity_snake}():
    pass
"""
 
Path(
    f"backend/app/services/{entity_snake}_service.py"
).write_text(
    service.strip(),
    encoding="utf-8"
)
 
#
# router template
#
 
router = f"""
from fastapi import APIRouter
from fastapi import HTTPException
 
from app.schemas.{entity_snake} import (
    {entity}Create,
    {entity}Response,
    {entity}Update
)
 
router = APIRouter(
    prefix="/{entity_snake}s",
    tags=["{entity_snake}s"]
)
"""
 
Path(
    f"backend/app/routers/{entity_snake}s.py"
).write_text(
    router.strip(),
    encoding="utf-8"
)
 
print("CRUD Factory v2 OK")