from sqlalchemy import text
 
from app.database import engine
 
 
def get_security_policies():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                policy_name,
                policy_status,
                created_at
            from security_policies
            order by id
        """)
    )
 
    security_policies = []
 
    for row in result:
        security_policies.append(
            {
                "id": row.id,
                "policy_name": row.policy_name,
                "policy_status": row.policy_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return security_policies