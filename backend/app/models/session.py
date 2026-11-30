from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class Session(Base):
 
    __tablename__ = "sessions"
 
    id = Column(Integer, primary_key=True)
 
    user_id = Column(Integer)
 
    session_token = Column(Text)
 
    created_at = Column(DateTime)
 
    expires_at = Column(DateTime)