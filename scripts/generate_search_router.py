from pathlib import Path
import sys
 
if len(sys.argv) != 2:
    print(
        "Uso: python generate_search_router.py users"
    )
    sys.exit(1)
 
resource = sys.argv[1]
 
content = f'''
from fastapi import APIRouter
from fastapi import Depends
 
from app.common.pagination import pagination_params
 
router = APIRouter(
    prefix="/{resource}",
    tags=["{resource}"]
)
 
@router.get("/")
def get_all(
    params = Depends(pagination_params)
):
 
    return {{
        "page": params["page"],
        "size": params["size"],
        "search": params["search"],
        "sort": params["sort"]
    }}
'''
 
output = (
    Path("backend/app/routers")
    / f"{resource}_search.py"
)
 
output.write_text(
    content.strip(),
    encoding="utf-8"
)
 
print(
    f"Generated: {output}"
)