from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ReadinessReview(Base):
 
    __tablename__ = "readiness_reviews"
 
    id = Column(Integer, primary_key=True)
 
    readiness_id = Column(Integer)
 
    review_status = Column(Text)
 
    reviewer_name = Column(Text)
 
    created_at = Column(DateTime)