from sqlalchemy import text
 
from app.database import engine
 
 
def get_role_permissions():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                role_id,
                permission_id,
                created_at
            from role_permissions
            order by id
        """)
    )
 
    role_permissions = []
 
    for row in result:
        role_permissions.append(
            {
                "id": row.id,
                "role_id": row.role_id,
                "permission_id": row.permission_id,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return role_permissions