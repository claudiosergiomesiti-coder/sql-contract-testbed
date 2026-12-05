from sqlalchemy import text
 
from app.database import engine
 
 
def get_sod_rules():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                rule_name,
                first_role,
                second_role,
                created_at
            from sod_rules
            order by id
        """)
    )
 
    sod_rules = []
 
    for row in result:
        sod_rules.append(
            {
                "id": row.id,
                "rule_name": row.rule_name,
                "first_role": row.first_role,
                "second_role": row.second_role,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return sod_rules