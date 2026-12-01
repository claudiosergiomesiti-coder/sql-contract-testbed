from sqlalchemy import text
 
from app.database import engine
 
 
def get_threat_classifications():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                incident_id,
                risk_level,
                classification_notes,
                created_at
            from threat_classifications
            order by id
        """)
    )
 
    threat_classifications = []
 
    for row in result:
        threat_classifications.append(
            {
                "id": row.id,
                "incident_id": row.incident_id,
                "risk_level": row.risk_level,
                "classification_notes": row.classification_notes,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return threat_classifications