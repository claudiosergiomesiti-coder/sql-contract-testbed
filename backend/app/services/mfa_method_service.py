from sqlalchemy import text
 
from app.database import engine
 
 
def get_mfa_methods():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                user_id,
                method_type,
                is_enabled,
                created_at
            from mfa_methods
            order by id
        """)
    )
 
    mfa_methods = []
 
    for row in result:
        mfa_methods.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "method_type": row.method_type,
                "is_enabled": row.is_enabled,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return mfa_methods