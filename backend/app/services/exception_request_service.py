from sqlalchemy import text
 
from app.database import engine
 
 
def get_exception_requests():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                request_name,
                request_status,
                requester_name,
                created_at
            from exception_requests
            order by id
        """)
    )
 
    exception_requests = []
 
    for row in result:
        exception_requests.append(
            {
                "id": row.id,
                "request_name": row.request_name,
                "request_status": row.request_status,
                "requester_name": row.requester_name,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return exception_requests