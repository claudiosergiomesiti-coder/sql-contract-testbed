from sqlalchemy import text
 
from app.database import engine
 
 
def get_sessions():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                user_id,
                session_token,
                created_at,
                expires_at
            from sessions
            order by id
        """)
    )
 
    sessions = []
 
    for row in result:
        sessions.append(
            {
                "id": row.id,
                "user_id": row.user_id,
                "session_token": row.session_token,
                "created_at": str(row.created_at),
                "expires_at": str(row.expires_at)
            }
        )
 
    connection.close()
 
    return sessions