from sqlalchemy import text
 
from app.database import engine
 
 
def get_incident_responses():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                incident_id,
                response_status,
                notes,
                created_at
            from incident_responses
            order by id
        """)
    )
 
    incident_responses = []
 
    for row in result:
        incident_responses.append(
            {
                "id": row.id,
                "incident_id": row.incident_id,
                "response_status": row.response_status,
                "notes": row.notes,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return incident_responses
