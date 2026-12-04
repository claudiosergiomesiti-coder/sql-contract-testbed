from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class ClosureValidation(Base):
 
    __tablename__ = "closure_validations"
 
    id = Column(Integer, primary_key=True)
 
    closure_id = Column(Integer)
 
    validation_status = Column(Text)
 
    validator_name = Column(Text)
 
    created_at = Column(DateTime)