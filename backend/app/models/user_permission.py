from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
 
from app.models import Base
 
 
class UserPermission(Base):
 
    __tablename__ = "user_permissions"
 
    id = Column(Integer, primary_key=True)
 
    user_id = Column(Integer)
 
    permission_id = Column(Integer)
 
    created_at = Column(DateTime)