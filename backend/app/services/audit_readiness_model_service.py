from sqlalchemy import text
 
from app.database import engine
 
 
def get_audit_readiness_models():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                audit_area,
                readiness_score,
                readiness_rating,
                created_at
            from audit_readiness_model
            order by id
        """)
    )
 
    audit_readiness_models = []
 
    for row in result:
        audit_readiness_models.append(
            {
                "id": row.id,
                "audit_area": row.audit_area,
                "readiness_score": float(row.readiness_score),
                "readiness_rating": row.readiness_rating,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return audit_readiness_models