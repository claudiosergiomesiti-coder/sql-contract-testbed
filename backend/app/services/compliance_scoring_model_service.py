from sqlalchemy import text
 
from app.database import engine
 
 
def get_compliance_scoring_models():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                policy_id,
                compliance_score,
                compliance_rating,
                created_at
            from compliance_scoring_model
            order by id
        """)
    )
 
    compliance_scoring_models = []
 
    for row in result:
        compliance_scoring_models.append(
            {
                "id": row.id,
                "policy_id": row.policy_id,
                "compliance_score": float(row.compliance_score),
                "compliance_rating": row.compliance_rating,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return compliance_scoring_models