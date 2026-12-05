from sqlalchemy import text
 
from app.database import engine
 
 
def get_control_scoring_models():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                control_id,
                effectiveness_score,
                effectiveness_rating,
                created_at
            from control_scoring_model
            order by id
        """)
    )
 
    control_scoring_models = []
 
    for row in result:
        control_scoring_models.append(
            {
                "id": row.id,
                "control_id": row.control_id,
                "effectiveness_score": row.effectiveness_score,
                "effectiveness_rating": row.effectiveness_rating,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return control_scoring_models