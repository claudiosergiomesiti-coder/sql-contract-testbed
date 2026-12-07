from sqlalchemy import text
 
from app.database import engine
 
 
def get_carriers(
    page=1,
    size=50,
    search=None,
    sort="id"
):
 
    offset = (page - 1) * size
 
    return {
        "page": page,
        "size": size,
        "total": 0,
        "items": []
    }