from sqlalchemy import text
 
from app.database import engine
 
 
def get_security_controls():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                control_name,
                control_status,
                created_at
            from security_controls
            order by id
        """)
    )
 
    security_controls = []
 
    for row in result:
        security_controls.append(
            {
                "id": row.id,
                "control_name": row.control_name,
                "control_status": row.control_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return security_controls