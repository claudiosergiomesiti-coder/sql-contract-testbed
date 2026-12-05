from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_scoring_models():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                likelihood_score,
                impact_score,
                risk_score,
                risk_rating,
                created_at
            from risk_scoring_model
            order by id
        """)
    )
 
    risk_scoring_models = []
 
    for row in result:
        risk_scoring_models.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "likelihood_score": row.likelihood_score,
                "impact_score": row.impact_score,
                "risk_score": row.risk_score,
                "risk_rating": row.risk_rating,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_scoring_models