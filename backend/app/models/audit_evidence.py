from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class AuditEvidence(Base):
 
    __tablename__ = "audit_evidence"
 
    id = Column(Integer, primary_key=True)
 
    evidence_name = Column(Text)
 
    evidence_type = Column(Text)
 
    evidence_status = Column(Text)
 
    created_at = Column(DateTime)