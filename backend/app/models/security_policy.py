from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class SecurityPolicy(Base):
 
    __tablename__ = "security_policies"
 
    id = Column(Integer, primary_key=True)
 
    policy_name = Column(Text)
 
    policy_status = Column(Text)
 
    created_at = Column(DateTime)