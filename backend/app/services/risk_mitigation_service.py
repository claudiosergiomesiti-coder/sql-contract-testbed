from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_mitigations():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                mitigation_name,
                mitigation_status,
                created_at
            from risk_mitigations
            order by id
        """)
    )
 
    risk_mitigations = []
 
    for row in result:
        risk_mitigations.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "mitigation_name": row.mitigation_name,
                "mitigation_status": row.mitigation_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_mitigations