from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskEscalation(Base):
 
    __tablename__ = "risk_escalations"
 
    id = Column(Integer, primary_key=True)
 
    risk_id = Column(Integer)
 
    escalation_status = Column(Text)
 
    escalation_reason = Column(Text)
 
    created_at = Column(DateTime)