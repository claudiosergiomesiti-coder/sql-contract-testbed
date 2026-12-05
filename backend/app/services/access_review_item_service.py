from sqlalchemy import text
 
from app.database import engine
 
 
def get_access_review_items():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                campaign_id,
                user_id,
                review_status,
                created_at
            from access_review_items
            order by id
        """)
    )
 
    access_review_items = []
 
    for row in result:
        access_review_items.append(
            {
                "id": row.id,
                "campaign_id": row.campaign_id,
                "user_id": row.user_id,
                "review_status": row.review_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return access_review_items