from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class LoginEvent(Base):
 
    __tablename__ = "login_events"
 
    id = Column(Integer, primary_key=True)
 
    user_id = Column(Integer)
 
    event_type = Column(Text)
 
    created_at = Column(DateTime)