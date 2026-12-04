from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RemediationPlan(Base):
 
    __tablename__ = "remediation_plans"
 
    id = Column(Integer, primary_key=True)
 
    finding_id = Column(Integer)
 
    plan_name = Column(Text)
 
    plan_status = Column(Text)
 
    created_at = Column(DateTime)