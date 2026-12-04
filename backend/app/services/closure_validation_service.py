from sqlalchemy import text
 
from app.database import engine
 
 
def get_closure_validations():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                closure_id,
                validation_status,
                validator_name,
                created_at
            from closure_validations
            order by id
        """)
    )
 
    closure_validations = []
 
    for row in result:
        closure_validations.append(
            {
                "id": row.id,
                "closure_id": row.closure_id,
                "validation_status": row.validation_status,
                "validator_name": row.validator_name,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return closure_validations