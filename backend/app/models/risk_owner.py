from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskOwner(Base):
 
    __tablename__ = "risk_owners"
 
    id = Column(Integer, primary_key=True)
 
    risk_id = Column(Integer)
 
    owner_name = Column(Text)
 
    owner_email = Column(Text)
 
    created_at = Column(DateTime)