from sqlalchemy import text
 
from app.database import engine
 
 
def get_audit_readiness():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                readiness_name,
                readiness_status,
                readiness_score,
                created_at
            from audit_readiness
            order by id
        """)
    )
 
    audit_readiness = []
 
    for row in result:
        audit_readiness.append(
            {
                "id": row.id,
                "readiness_name": row.readiness_name,
                "readiness_status": row.readiness_status,
                "readiness_score": row.readiness_score,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return audit_readiness