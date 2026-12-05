from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskScoringModel(Base):
 
    __tablename__ = "risk_scoring_model"
 
    id = Column(Integer, primary_key=True)
 
    risk_id = Column(Integer)
 
    likelihood_score = Column(Integer)
 
    impact_score = Column(Integer)
 
    risk_score = Column(Integer)
 
    risk_rating = Column(Text)
 
    created_at = Column(DateTime)