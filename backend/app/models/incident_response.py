from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class IncidentResponse(Base):
 
    __tablename__ = "incident_responses"
 
    id = Column(Integer, primary_key=True)
 
    incident_id = Column(Integer)
 
    response_status = Column(Text)
 
    notes = Column(Text)
 
    created_at = Column(DateTime)