from sqlalchemy import text
 
from app.database import engine
 
 
def get_evidence_reviews():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                evidence_id,
                review_status,
                reviewer_name,
                created_at
            from evidence_reviews
            order by id
        """)
    )
 
    evidence_reviews = []
 
    for row in result:
        evidence_reviews.append(
            {
                "id": row.id,
                "evidence_id": row.evidence_id,
                "review_status": row.review_status,
                "reviewer_name": row.reviewer_name,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return evidence_reviews