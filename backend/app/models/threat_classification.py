from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ThreatClassification(Base):
 
    __tablename__ = "threat_classifications"
 
    id = Column(Integer, primary_key=True)
 
    incident_id = Column(Integer)
 
    risk_level = Column(Text)
 
    classification_notes = Column(Text)
 
    created_at = Column(DateTime)