from sqlalchemy import text
 
from app.database import engine
 
 
def get_validation_approvals():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                validation_id,
                approval_status,
                approver_name,
                created_at
            from validation_approvals
            order by id
        """)
    )
 
    validation_approvals = []
 
    for row in result:
        validation_approvals.append(
            {
                "id": row.id,
                "validation_id": row.validation_id,
                "approval_status": row.approval_status,
                "approver_name": row.approver_name,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return validation_approvals