from sqlalchemy import text
 
from app.database import engine
 
 
def get_executive_metrics():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                metric_name,
                metric_value,
                created_at
            from executive_metrics
            order by id
        """)
    )
 
    executive_metrics = []
 
    for row in result:
        executive_metrics.append(
            {
                "id": row.id,
                "metric_name": row.metric_name,
                "metric_value": float(row.metric_value),
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return executive_metrics