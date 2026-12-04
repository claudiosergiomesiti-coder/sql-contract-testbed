from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskMitigation(Base):
 
    __tablename__ = "risk_mitigations"
 
    id = Column(Integer, primary_key=True)
 
    risk_id = Column(Integer)
 
    mitigation_name = Column(Text)
 
    mitigation_status = Column(Text)
 
    created_at = Column(DateTime)