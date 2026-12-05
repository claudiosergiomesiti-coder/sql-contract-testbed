from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class AccessReviewItem(Base):
 
    __tablename__ = "access_review_items"
 
    id = Column(Integer, primary_key=True)
 
    campaign_id = Column(Integer)
 
    user_id = Column(Integer)
 
    review_status = Column(Text)
 
    created_at = Column(DateTime)