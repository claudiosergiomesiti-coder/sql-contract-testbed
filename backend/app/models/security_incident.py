from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SecurityIncident(Base):
 
    __tablename__ = "security_incidents"
 
    id = Column(Integer, primary_key=True)
 
    incident_type = Column(Text)
 
    severity = Column(Text)
 
    description = Column(Text)
 
    created_at = Column(DateTime)