from sqlalchemy import text
 
from app.database import engine
 
 
def get_permissions():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                name,
                description,
                created_at
            from permissions
            order by id
        """)
    )
 
    permissions = []
 
    for row in result:
 
        permissions.append(
            {
                "id": row.id,
                "name": row.name,
                "description": row.description,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return permissions