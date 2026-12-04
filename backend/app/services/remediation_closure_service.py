from sqlalchemy import text
 
from app.database import engine
 
 
def get_remediation_closures():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                tracking_id,
                closure_status,
                closure_notes,
                created_at
            from remediation_closures
            order by id
        """)
    )
 
    remediation_closures = []
 
    for row in result:
        remediation_closures.append(
            {
                "id": row.id,
                "tracking_id": row.tracking_id,
                "closure_status": row.closure_status,
                "closure_notes": row.closure_notes,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return remediation_closures