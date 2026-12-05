from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_escalations():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                escalation_status,
                escalation_reason,
                created_at
            from risk_escalations
            order by id
        """)
    )
 
    risk_escalations = []
 
    for row in result:
        risk_escalations.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "escalation_status": row.escalation_status,
                "escalation_reason": row.escalation_reason,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_escalations