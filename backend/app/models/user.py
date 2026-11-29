from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Text
from sqlalchemy import DateTime
 
from app.models import Base
 
 
class User(Base):
 
    __tablename__ = "users"
 
    id = Column(Integer, primary_key=True)
 
    username = Column(Text)
 
    email = Column(Text)
 
    role_id = Column(Integer)
 
    created_at = Column(DateTime)