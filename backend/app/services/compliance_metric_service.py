from sqlalchemy import text
 
from app.database import engine
 
 
def get_compliance_metrics():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                metric_name,
                metric_value,
                created_at
            from compliance_metrics
            order by id
        """)
    )
 
    compliance_metrics = []
 
    for row in result:
        compliance_metrics.append(
            {
                "id": row.id,
                "metric_name": row.metric_name,
                "metric_value": row.metric_value,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return compliance_metrics