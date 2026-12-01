from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SecurityControl(Base):
 
    __tablename__ = "security_controls"
 
    id = Column(Integer, primary_key=True)
 
    control_name = Column(Text)
 
    control_status = Column(Text)
 
    created_at = Column(DateTime)