from pathlib import Path
import sys
 
 
if len(sys.argv) < 3:
    print(
        "Uso: python generate_schema.py ClassName campo1:str campo2:int"
    )
    sys.exit(1)
 
class_name = sys.argv[1]
 
fields = sys.argv[2:]
 
lines = []
 
lines.append("from pydantic import BaseModel")
lines.append("")
lines.append("")
lines.append(
    f"class {class_name}Response(BaseModel):"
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
lines.append("")
lines.append(
    "        from_attributes = True"
)
 
filename = (
    class_name
    .replace("Response", "")
    .lower()
)
 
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