from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
 
from app.models import Base
 
 
class RolePermission(Base):
 
    __tablename__ = "role_permissions"
 
    id = Column(Integer, primary_key=True)
 
    role_id = Column(Integer)
 
    permission_id = Column(Integer)
 
    created_at = Column(DateTime)