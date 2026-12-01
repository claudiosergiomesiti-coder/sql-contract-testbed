from sqlalchemy import Boolean
from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class MfaMethod(Base):
 
    __tablename__ = "mfa_methods"
 
    id = Column(Integer, primary_key=True)
 
    user_id = Column(Integer)
 
    method_type = Column(Text)
 
    is_enabled = Column(Boolean)
 
    created_at = Column(DateTime)