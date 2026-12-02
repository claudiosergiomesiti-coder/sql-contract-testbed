from sqlalchemy import text
 
from app.database import engine
 
 
def get_policy_exceptions():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                policy_id,
                exception_status,
                exception_reason,
                created_at
            from policy_exceptions
            order by id
        """)
    )
 
    policy_exceptions = []
 
    for row in result:
        policy_exceptions.append(
            {
                "id": row.id,
                "policy_id": row.policy_id,
                "exception_status": row.exception_status,
                "exception_reason": row.exception_reason,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return policy_exceptions