from sqlalchemy import text
 
from app.database import engine
 
 
def get_access_review_campaigns():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                campaign_name,
                campaign_status,
                start_date,
                due_date,
                created_at
            from access_review_campaigns
            order by id
        """)
    )
 
    campaigns = []
 
    for row in result:
        campaigns.append(
            {
                "id": row.id,
                "campaign_name": row.campaign_name,
                "campaign_status": row.campaign_status,
                "start_date": str(row.start_date),
                "due_date": str(row.due_date),
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return campaigns