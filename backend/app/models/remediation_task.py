from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RemediationTask(Base):
 
    __tablename__ = "remediation_tasks"
 
    id = Column(Integer, primary_key=True)
 
    plan_id = Column(Integer)
 
    task_name = Column(Text)
 
    task_status = Column(Text)
 
    created_at = Column(DateTime)