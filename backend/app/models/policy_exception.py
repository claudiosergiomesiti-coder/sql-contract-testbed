from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class PolicyException(Base):
 
    __tablename__ = "policy_exceptions"
 
    id = Column(Integer, primary_key=True)
 
    policy_id = Column(Integer)
 
    exception_status = Column(Text)
 
    exception_reason = Column(Text)
 
    created_at = Column(DateTime)