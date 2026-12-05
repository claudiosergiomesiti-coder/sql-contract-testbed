from sqlalchemy import text
 
from app.database import engine
 
 
def get_exception_approvals():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                request_id,
                approver_name,
                decision,
                created_at
            from exception_approvals
            order by id
        """)
    )
 
    exception_approvals = []
 
    for row in result:
        exception_approvals.append(
            {
                "id": row.id,
                "request_id": row.request_id,
                "approver_name": row.approver_name,
                "decision": row.decision,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return exception_approvals
 