from sqlalchemy import Column, Integer, String, Float, DateTime
from datetime import datetime
from database.db import Base


class SOSCase(Base):
    __tablename__ = "sos_cases"

    id = Column(Integer, primary_key=True, index=True)
    transcript = Column(String)
    summary = Column(String)
    urgency = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    status = Column(String, default="OPEN")
    created_at = Column(DateTime, default=datetime.utcnow)
