from sqlalchemy import text
 
from app.database import engine
 
 
def get_audit_evidence():
 
    connection = engine.connect()
 
    result = connection.execute(
        text("""
            select
                id,
                evidence_name,
                evidence_type,
                evidence_status,
                created_at
            from audit_evidence
            order by id
        """)
    )
 
    audit_evidence = []
 
    for row in result:
        audit_evidence.append(
            {
                "id": row.id,
                "evidence_name": row.evidence_name,
                "evidence_type": row.evidence_type,
                "evidence_status": row.evidence_status,
                "created_at": str(row.created_at)
            }
        )
 
    connection.close()
 
    return audit_evidence