from sqlalchemy import text
 
from app.database import engine
 
 
def get_remediation_tasks():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                plan_id,
                task_name,
                task_status,
                created_at
            from remediation_tasks
            order by id
        """)
    )
 
    remediation_tasks = []
 
    for row in result:
        remediation_tasks.append(
            {
                "id": row.id,
                "plan_id": row.plan_id,
                "task_name": row.task_name,
                "task_status": row.task_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return remediation_tasks