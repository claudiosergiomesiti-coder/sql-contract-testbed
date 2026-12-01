from sqlalchemy import text
 
from app.database import engine
 
 
def get_security_incidents():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                incident_type,
                severity,
                description,
                created_at
            from security_incidents
            order by id
        """)
    )
 
    security_incidents = []
 
    for row in result:
        security_incidents.append(
            {
                "id": row.id,
                "incident_type": row.incident_type,
                "severity": row.severity,
                "description": row.description,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return security_incidents