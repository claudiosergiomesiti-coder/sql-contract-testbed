from sqlalchemy import text
 
from app.database import engine
 
 
def get_risk_reviews():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                risk_id,
                review_status,
                review_notes,
                created_at
            from risk_reviews
            order by id
        """)
    )
 
    risk_reviews = []
 
    for row in result:
        risk_reviews.append(
            {
                "id": row.id,
                "risk_id": row.risk_id,
                "review_status": row.review_status,
                "review_notes": row.review_notes,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return risk_reviews