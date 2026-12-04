from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RemediationClosure(Base):
 
    __tablename__ = "remediation_closures"
 
    id = Column(Integer, primary_key=True)
 
    tracking_id = Column(Integer)
 
    closure_status = Column(Text)
 
    closure_notes = Column(Text)
 
    created_at = Column(DateTime)