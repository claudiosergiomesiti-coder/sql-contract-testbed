from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Numeric
from sqlalchemy import Text
 
from app.models import Base
 
 
class AuditReadinessModel(Base):
 
    __tablename__ = "audit_readiness_model"
 
    id = Column(Integer, primary_key=True)
 
    audit_area = Column(Text)
 
    readiness_score = Column(Numeric)
 
    readiness_rating = Column(Text)
 
    created_at = Column(DateTime)