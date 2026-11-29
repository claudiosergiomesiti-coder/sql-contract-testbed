from sqlalchemy import text
 
from app.database import engine
 
 
def get_roles():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                name,
                description,
                created_at
            from roles
            order by id
        """)
    )
 
    roles = []
 
    for row in result:
 
        roles.append(
            {
                "id": row.id,
                "name": row.name,
                "description": row.description,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return roles