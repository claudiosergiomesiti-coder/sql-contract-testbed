from sqlalchemy import text
 
from app.database import engine
 
 
def get_remediation_tracking():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                task_id,
                tracking_status,
                progress_percent,
                created_at
            from remediation_tracking
            order by id
        """)
    )
 
    remediation_tracking = []
 
    for row in result:
        remediation_tracking.append(
            {
                "id": row.id,
                "task_id": row.task_id,
                "tracking_status": row.tracking_status,
                "progress_percent": row.progress_percent,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return remediation_tracking