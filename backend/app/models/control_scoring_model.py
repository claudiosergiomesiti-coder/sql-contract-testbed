from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ControlScoringModel(Base):
 
    __tablename__ = "control_scoring_model"
 
    id = Column(Integer, primary_key=True)
 
    control_id = Column(Integer)
 
    effectiveness_score = Column(Integer)
 
    effectiveness_rating = Column(Text)
 
    created_at = Column(DateTime)