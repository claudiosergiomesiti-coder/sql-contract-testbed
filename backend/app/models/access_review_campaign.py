from sqlalchemy import Column
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class AccessReviewCampaign(Base):
 
    __tablename__ = "access_review_campaigns"
 
    id = Column(Integer, primary_key=True)
 
    campaign_name = Column(Text)
 
    campaign_status = Column(Text)
 
    start_date = Column(Date)
 
    due_date = Column(Date)
 
    created_at = Column(DateTime)