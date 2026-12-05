from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import Text
 
from app.models import Base
 
 
class ExecutiveKPIModel(Base):
 
    __tablename__ = "executive_kpi_model"
 
    id = Column(Integer, primary_key=True)
 
    kpi_name = Column(Text)
 
    kpi_value = Column(Numeric)
 
    kpi_status = Column(Text)
 
    created_at = Column(DateTime)