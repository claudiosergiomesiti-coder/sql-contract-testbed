from sqlalchemy import text
 
from app.database import engine
 
 
def get_sod_violations():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                user_id,
                rule_id,
                violation_status,
                created_at
            from sod_violations
            order by id
        """)
    )
 
    sod_violations = []
 
    for row in result:
        sod_violations.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "rule_id": row.rule_id,
                "violation_status": row.violation_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return sod_violations