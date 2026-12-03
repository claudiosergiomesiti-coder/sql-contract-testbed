from sqlalchemy import text
 
from app.database import engine
 
 
def get_audit_events():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                event_type,
                event_message,
                created_at
            from audit_events
            order by id
        """)
    )
 
    audit_events = []
 
    for row in result:
        audit_events.append(
            {
                "id": row.id,
                "event_type": row.event_type,
                "event_message": row.event_message,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return audit_events