from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import Text
 
from app.models import Base
 
 
class ComplianceScoringModel(Base):
 
    __tablename__ = "compliance_scoring_model"
 
    id = Column(Integer, primary_key=True)
 
    policy_id = Column(Integer)
 
    compliance_score = Column(Numeric)
 
    compliance_rating = Column(Text)
 
    created_at = Column(DateTime)