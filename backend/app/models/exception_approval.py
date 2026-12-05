from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ExceptionApproval(Base):
 
    __tablename__ = "exception_approvals"
 
    id = Column(Integer, primary_key=True)
 
    request_id = Column(Integer)
 
    approver_name = Column(Text)
 
    decision = Column(Text)
 
    created_at = Column(DateTime)