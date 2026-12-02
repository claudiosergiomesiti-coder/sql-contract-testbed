from sqlalchemy import text
 
from app.database import engine
 
 
def get_control_tests():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                control_id,
                test_status,
                test_result,
                created_at
            from control_tests
            order by id
        """)
    )
 
    control_tests = []
 
    for row in result:
        control_tests.append(
            {
                "id": row.id,
                "control_id": row.control_id,
                "test_status": row.test_status,
                "test_result": row.test_result,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return control_tests