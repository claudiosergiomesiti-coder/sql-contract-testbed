from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class Permission(Base):
 
    __tablename__ = "permissions"
 
    id = Column(Integer, primary_key=True)
 
    name = Column(Text)
 
    description = Column(Text)
 
    created_at = Column(DateTime)