from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_assessments():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                assessment_score,
                assessment_status,
                created_at
            from risk_assessments
            order by id
        """)
    )
 
    risk_assessments = []
 
    for row in result:
        risk_assessments.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "assessment_score": row.assessment_score,
                "assessment_status": row.assessment_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_assessments