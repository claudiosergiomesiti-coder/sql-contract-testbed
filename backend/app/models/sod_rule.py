from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SoDRule(Base):
 
    __tablename__ = "sod_rules"
 
    id = Column(Integer, primary_key=True)
 
    rule_name = Column(Text)
 
    first_role = Column(Text)
 
    second_role = Column(Text)
 
    created_at = Column(DateTime)