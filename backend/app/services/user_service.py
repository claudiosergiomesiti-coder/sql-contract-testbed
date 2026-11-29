from sqlalchemy import text
 
from app.database import engine
 
 
def get_users():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                username,
                email,
                role_id,
                created_at
            from users
            order by id
        """)
    )
 
    users = []
 
    for row in result:
 
        users.append(
            {
                "id": row.id,
                "username": row.username,
                "email": row.email,
                "role_id": row.role_id,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return users