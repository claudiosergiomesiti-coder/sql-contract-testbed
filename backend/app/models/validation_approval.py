from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ValidationApproval(Base):
 
    __tablename__ = "validation_approvals"
 
    id = Column(Integer, primary_key=True)
 
    validation_id = Column(Integer)
 
    approval_status = Column(Text)
 
    approver_name = Column(Text)
 
    created_at = Column(DateTime)