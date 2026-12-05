from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ExceptionRequest(Base):
 
    __tablename__ = "exception_requests"
 
    id = Column(Integer, primary_key=True)
 
    request_name = Column(Text)
 
    request_status = Column(Text)
 
    requester_name = Column(Text)
 
    created_at = Column(DateTime)