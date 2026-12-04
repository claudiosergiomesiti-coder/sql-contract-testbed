from sqlalchemy import text
 
from app.database import engine
 
 
def get_readiness_reviews():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                readiness_id,
                review_status,
                reviewer_name,
                created_at
            from readiness_reviews
            order by id
        """)
    )
 
    readiness_reviews = []
 
    for row in result:
        readiness_reviews.append(
            {
                "id": row.id,
                "readiness_id": row.readiness_id,
                "review_status": row.review_status,
                "reviewer_name": row.reviewer_name,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return readiness_reviews