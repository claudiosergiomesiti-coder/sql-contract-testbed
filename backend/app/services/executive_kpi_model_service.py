from sqlalchemy import text
 
from app.database import engine
 
 
def get_executive_kpi_models():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                kpi_name,
                kpi_value,
                kpi_status,
                created_at
            from executive_kpi_model
            order by id
        """)
    )
 
    executive_kpi_models = []
 
    for row in result:
        executive_kpi_models.append(
            {
                "id": row.id,
                "kpi_name": row.kpi_name,
                "kpi_value": float(row.kpi_value),
                "kpi_status": row.kpi_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return executive_kpi_models