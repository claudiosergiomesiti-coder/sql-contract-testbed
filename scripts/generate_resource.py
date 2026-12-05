from pathlib import Path
import sys
 
if len(sys.argv) < 3:
    print(
        "Uso: python generate_resource.py Session session_token:str user_id:int"
    )
    sys.exit(1)
 
entity = sys.argv[1]
fields = sys.argv[2:]
 
entity_snake = entity.lower()
route_name = entity_snake + "s"
 
#
# SCHEMA
#
 
schema_lines = []
 
schema_lines.append("from pydantic import BaseModel")
schema_lines.append("")
schema_lines.append("")
 
schema_lines.append(
    f"class {entity}Response(BaseModel):"
)
schema_lines.append("")
schema_lines.append("    id: int")
 
for field in fields:
    name, field_type = field.split(":")
    schema_lines.append(
        f"    {name}: {field_type}"
    )
 
schema_lines.append("")
schema_lines.append("    class Config:")
schema_lines.append("        from_attributes = True")
schema_lines.append("")
schema_lines.append("")
 
schema_lines.append(
    f"class {entity}Create(BaseModel):"
)
 
for field in fields:
    name, field_type = field.split(":")
    schema_lines.append(
        f"    {name}: {field_type}"
    )
 
schema_lines.append("")
schema_lines.append("")
 
schema_lines.append(
    f"class {entity}Update(BaseModel):"
)
 
for field in fields:
    name, field_type = field.split(":")
    schema_lines.append(
        f"    {name}: {field_type} | None = None"
    )
 
schema_file = (
    Path("backend/app/schemas")
    / f"{entity_snake}.py"
)
 
schema_file.write_text(
    "\n".join(schema_lines),
    encoding="utf-8"
)
 
#
# SERVICE
#
 
service_lines = []
 
service_lines.append(
    f"def get_{route_name}():"
)
service_lines.append(
    "    return []"
)
 
service_file = (
    Path("backend/app/services")
    / f"{entity_snake}_service.py"
)
 
service_file.write_text(
    "\n".join(service_lines),
    encoding="utf-8"
)
 
#
# ROUTER
#
 
router_lines = []
 
router_lines.append(
    "from fastapi import APIRouter"
)
router_lines.append("")
 
router_lines.append(
    f"from app.schemas.{entity_snake} import ("
)
router_lines.append(
    f"    {entity}Response,"
)
router_lines.append(
    f"    {entity}Create,"
)
router_lines.append(
    f"    {entity}Update"
)
router_lines.append(")")
router_lines.append("")
 
router_lines.append(
    f"from app.services.{entity_snake}_service import get_{route_name}"
)
 
router_lines.append("")
router_lines.append("")
 
router_lines.append(
    "router = APIRouter("
)
router_lines.append(
    f'    prefix="/{route_name}",'
)
router_lines.append(
    f'    tags=["{route_name}"]'
)
router_lines.append(")")
router_lines.append("")
 
router_lines.append(
    "@router.get("
)
router_lines.append(
    '    "/",'
)
router_lines.append(
    f"    response_model=list[{entity}Response]"
)
router_lines.append(")")
router_lines.append(
    "def get_all():"
)
router_lines.append(
    f"    return get_{route_name}()"
)
router_lines.append("")
 
router_lines.append(
    "@router.post("
)
router_lines.append(
    '    "/",'
)
router_lines.append(
    f"    response_model={entity}Response"
)
router_lines.append(")")
router_lines.append(
    f"def create(item: {entity}Create):"
)
router_lines.append(
    "    return item"
)
 
router_file = (
    Path("backend/app/routers")
    / f"{route_name}.py"
)
 
router_file.write_text(
    "\n".join(router_lines),
    encoding="utf-8"
)
 
print(
    f"Generated schema: {schema_file}"
)
 
print(
    f"Generated service: {service_file}"
)
 
print(
    f"Generated router: {router_file}"
)