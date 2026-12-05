from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SoDViolation(Base):
 
    __tablename__ = "sod_violations"
 
    id = Column(Integer, primary_key=True)
 
    user_id = Column(Integer)
 
    rule_id = Column(Integer)
 
    violation_status = Column(Text)
 
    created_at = Column(DateTime)