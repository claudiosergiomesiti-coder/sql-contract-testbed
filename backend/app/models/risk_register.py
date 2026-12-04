from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskRegister(Base):
 
    __tablename__ = "risk_register"
 
    id = Column(Integer, primary_key=True)
 
    risk_name = Column(Text)
 
    risk_category = Column(Text)
 
    risk_severity = Column(Text)
 
    risk_owner = Column(Text)
 
    created_at = Column(DateTime)