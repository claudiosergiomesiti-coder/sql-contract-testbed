from sqlalchemy import text
 
from app.database import engine
 
 
def get_categories(
    page=1,
    size=50,
    search=None,
    sort='id'
):
 
    return {
        'page': page,
        'size': size,
        'total': 0,
        'items': []
    }