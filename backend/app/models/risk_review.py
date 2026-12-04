from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class RiskReview(Base):
 
    __tablename__ = "risk_reviews"
 
    id = Column(Integer, primary_key=True)
 
    risk_id = Column(Integer)
 
    review_status = Column(Text)
 
    review_notes = Column(Text)
 
    created_at = Column(DateTime)