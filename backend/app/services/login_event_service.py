from sqlalchemy import text
 
from app.database import engine
 
 
def get_login_events():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                user_id,
                event_type,
                created_at
            from login_events
            order by id
        """)
    )
 
    login_events = []
 
    for row in result:
        login_events.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "event_type": row.event_type,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return login_events