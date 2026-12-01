from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SecurityMetric(Base):
 
    __tablename__ = "security_metrics"
 
    id = Column(Integer, primary_key=True)
 
    metric_name = Column(Text)
 
    metric_value = Column(Integer)
 
    created_at = Column(DateTime)