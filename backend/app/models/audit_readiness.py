from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class AuditReadiness(Base):
 
    __tablename__ = "audit_readiness"
 
    id = Column(Integer, primary_key=True)
 
    readiness_name = Column(Text)
 
    readiness_status = Column(Text)
 
    readiness_score = Column(Integer)
 
    created_at = Column(DateTime)