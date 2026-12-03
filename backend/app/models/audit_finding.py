from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class AuditFinding(Base):
 
    __tablename__ = "audit_findings"
 
    id = Column(Integer, primary_key=True)
 
    finding_title = Column(Text)
 
    finding_severity = Column(Text)
 
    finding_status = Column(Text)
 
    created_at = Column(DateTime)