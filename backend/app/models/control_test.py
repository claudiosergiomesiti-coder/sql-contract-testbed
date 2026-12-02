from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ControlTest(Base):
 
    __tablename__ = "control_tests"
 
    id = Column(Integer, primary_key=True)
 
    control_id = Column(Integer)
 
    test_status = Column(Text)
 
    test_result = Column(Text)
 
    created_at = Column(DateTime)