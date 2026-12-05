from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import Text
 
from app.models import Base
 
 
class ExecutiveMetric(Base):
 
    __tablename__ = "executive_metrics"
 
    id = Column(Integer, primary_key=True)
 
    metric_name = Column(Text)
 
    metric_value = Column(Numeric)
 
    created_at = Column(DateTime)