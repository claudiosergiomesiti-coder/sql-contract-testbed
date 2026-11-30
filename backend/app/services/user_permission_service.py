from sqlalchemy import text
 
from app.database import engine
 
 
def get_user_permissions():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                user_id,
                permission_id,
                created_at
            from user_permissions
            order by id
        """)
    )
 
    user_permissions = []
 
    for row in result:
        user_permissions.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "permission_id": row.permission_id,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return user_permissions