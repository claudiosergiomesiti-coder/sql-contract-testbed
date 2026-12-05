from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Integer
from sqlalchemy import Text
 
from app.models import Base
 
 
class DashboardSnapshot(Base):
 
    __tablename__ = "dashboard_snapshots"
 
    id = Column(Integer, primary_key=True)
 
    snapshot_name = Column(Text)
 
    snapshot_status = Column(Text)
 
    created_at = Column(DateTime)