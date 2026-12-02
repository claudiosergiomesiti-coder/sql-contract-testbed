from sqlalchemy import text
 
from app.database import engine
 
 
def get_control_effectiveness():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                control_id,
                effectiveness_status,
                effectiveness_score,
                created_at
            from control_effectiveness
            order by id
        """)
    )
 
    control_effectiveness = []
 
    for row in result:
        control_effectiveness.append(
            {
                "id": row.id,
                "control_id": row.control_id,
                "effectiveness_status": row.effectiveness_status,
                "effectiveness_score": row.effectiveness_score,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return control_effectiveness