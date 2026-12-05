from pathlib import Path
import sys
 
if len(sys.argv) < 3:
    print(
        "Uso: python generate_schema.py User username:str email:str"
    )
    sys.exit(1)
 
entity_name = sys.argv[1]
 
fields = sys.argv[2:]
 
lines = []
 
lines.append("from pydantic import BaseModel")
lines.append("")
lines.append("")
 
# Response
lines.append(
    f"class {entity_name}Response(BaseModel):"
)
 
lines.append("")
lines.append("    id: int")
 
for field in fields:
 
    name, field_type = field.split(":")
 
    lines.append(
        f"    {name}: {field_type}"
    )
 
lines.append("")
lines.append("    class Config:")
lines.append("        from_attributes = True")
lines.append("")
lines.append("")
 
# Create
lines.append(
    f"class {entity_name}Create(BaseModel):"
)
 
lines.append("")
 
for field in fields:
 
    name, field_type = field.split(":")
 
    lines.append(
        f"    {name}: {field_type}"
    )
 
lines.append("")
lines.append("")
 
# Update
lines.append(
    f"class {entity_name}Update(BaseModel):"
)
 
lines.append("")
 
for field in fields:
 
    name, field_type = field.split(":")
 
    lines.append(
        f"    {name}: {field_type} | None = None"
    )
 
filename = entity_name.lower()
 
output_file = (
    Path("backend/app/schemas")
    / f"{filename}.py"
)
 
output_file.write_text(
    "\n".join(lines),
    encoding="utf-8"
)
 
print(
    f"Generated: {output_file}"
)
 
print(
    f"Schema Factory v2 -> {entity_name}"
)