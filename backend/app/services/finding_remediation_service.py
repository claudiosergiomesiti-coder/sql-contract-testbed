from sqlalchemy import text
 
from app.database import engine
 
 
def get_finding_remediations():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                finding_id,
                remediation_status,
                remediation_owner,
                created_at
            from finding_remediations
            order by id
        """)
    )
 
    finding_remediations = []
 
    for row in result:
        finding_remediations.append(
            {
                "id": row.id,
                "finding_id": row.finding_id,
                "remediation_status": row.remediation_status,
                "remediation_owner": row.remediation_owner,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return finding_remediations