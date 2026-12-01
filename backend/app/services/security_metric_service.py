from sqlalchemy import text
 
from app.database import engine
 
 
def get_security_metrics():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                metric_name,
                metric_value,
                created_at
            from security_metrics
            order by id
        """)
    )
 
    security_metrics = []
 
    for row in result:
        security_metrics.append(
            {
                "id": row.id,
                "metric_name": row.metric_name,
                "metric_value": row.metric_value,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return security_metrics