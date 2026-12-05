from sqlalchemy import text
 
from app.database import engine
 
 
def get_dashboard_snapshots():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                snapshot_name,
                snapshot_status,
                created_at
            from dashboard_snapshots
            order by id
        """)
    )
 
    dashboard_snapshots = []
 
    for row in result:
        dashboard_snapshots.append(
            {
                "id": row.id,
                "snapshot_name": row.snapshot_name,
                "snapshot_status": row.snapshot_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return dashboard_snapshots