from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RemediationTracking(Base):
 
    __tablename__ = "remediation_tracking"
 
    id = Column(Integer, primary_key=True)
 
    task_id = Column(Integer)
 
    tracking_status = Column(Text)
 
    progress_percent = Column(Integer)
 
    created_at = Column(DateTime)