from sqlalchemy import Column, String, Float
from database import Base


class RescueCase(Base):
    __tablename__ = "cases"

    id = Column(String, primary_key=True)
    lat = Column(Float)
    lng = Column(Float)
    urgency = Column(String)
    summary = Column(String)
