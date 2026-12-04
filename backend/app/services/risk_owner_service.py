from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_owners():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                owner_name,
                owner_email,
                created_at
            from risk_owners
            order by id
        """)
    )
 
    risk_owners = []
 
    for row in result:
        risk_owners.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "owner_name": row.owner_name,
                "owner_email": row.owner_email,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_owners