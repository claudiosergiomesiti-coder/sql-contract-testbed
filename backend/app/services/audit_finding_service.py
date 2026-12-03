from sqlalchemy import text
 
from app.database import engine
 
 
def get_audit_findings():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                finding_title,
                finding_severity,
                finding_status,
                created_at
            from audit_findings
            order by id
        """)
    )
 
    audit_findings = []
 
    for row in result:
        audit_findings.append(
            {
                "id": row.id,
                "finding_title": row.finding_title,
                "finding_severity": row.finding_severity,
                "finding_status": row.finding_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return audit_findings