from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_register():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_name,
                risk_category,
                risk_severity,
                risk_owner,
                created_at
            from risk_register
            order by id
        """)
    )
 
    risks = []
 
    for row in result:
        risks.append(
            {
                "id": row.id,
                "risk_name": row.risk_name,
                "risk_category": row.risk_category,
                "risk_severity": row.risk_severity,
                "risk_owner": row.risk_owner,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risks