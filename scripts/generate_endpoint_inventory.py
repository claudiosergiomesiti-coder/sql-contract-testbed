import json
import urllib.request
from pathlib import Path
 
OPENAPI_URL = "http://127.0.0.1:8000/openapi.json"
 
with urllib.request.urlopen(OPENAPI_URL) as response:
    spec = json.loads(
        response.read().decode("utf-8")
    )
 
output = []
 
output.append("# Endpoint Inventory")
output.append("")
output.append(
    "Generated automatically from OpenAPI."
)
output.append("")
 
paths = spec.get("paths", {})
 
for path in sorted(paths.keys()):
 
    methods = paths[path]
 
    for method in methods:
 
        operation = methods[method]
 
        tags = operation.get("tags", [])
        summary = operation.get("summary", "")
 
        output.append(
            f"- {method.upper()} {path}"
        )
 
        if tags:
            output.append(
                f"  - tags: {', '.join(tags)}"
            )
 
        if summary:
            output.append(
                f"  - summary: {summary}"
            )
 
endpoint_count = sum(
    len(methods)
    for methods in paths.values()
)
 
output.append("")
output.append(
    f"Total endpoints: {endpoint_count}"
)
 
output_file = Path(
    "docs/endpoints_inventory.md"
)
 
output_file.write_text(
    "\n".join(output),
    encoding="utf-8"
)
 
print(
    f"Generated: {output_file}"
)
 
print(
    f"Total endpoints: {endpoint_count}"
)