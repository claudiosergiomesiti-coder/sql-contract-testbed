from sqlalchemy import text
 
from app.database import engine
 
 
def get_remediation_plans():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                finding_id,
                plan_name,
                plan_status,
                created_at
            from remediation_plans
            order by id
        """)
    )
 
    remediation_plans = []
 
    for row in result:
        remediation_plans.append(
            {
                "id": row.id,
                "finding_id": row.finding_id,
                "plan_name": row.plan_name,
                "plan_status": row.plan_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return remediation_plans