from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class FindingRemediation(Base):
 
    __tablename__ = "finding_remediations"
 
    id = Column(Integer, primary_key=True)
 
    finding_id = Column(Integer)
 
    remediation_status = Column(Text)
 
    remediation_owner = Column(Text)
 
    created_at = Column(DateTime)