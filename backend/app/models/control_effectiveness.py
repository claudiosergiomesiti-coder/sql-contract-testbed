from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ControlEffectiveness(Base):
 
    __tablename__ = "control_effectiveness"
 
    id = Column(Integer, primary_key=True)
 
    control_id = Column(Integer)
 
    effectiveness_status = Column(Text)
 
    effectiveness_score = Column(Integer)
 
    created_at = Column(DateTime)