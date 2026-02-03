from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from .db import Base

class ServiceRequest(Base):
    __tablename__ = "service_requests"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    category = Column(String, nullable=False)     # IT/Admin/Facilities
    description = Column(String, nullable=False)
    priority = Column(String, nullable=False)     # Low/Medium/High
    status = Column(String, nullable=False, default="Open")
    requester_name = Column(String, nullable=False)
    requester_email = Column(String, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
