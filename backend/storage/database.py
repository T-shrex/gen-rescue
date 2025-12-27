from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

engine = create_engine("sqlite:///cases.db")
Session = sessionmaker(bind=engine)
Base = declarative_base()

class SOSCase(Base):
    __tablename__ = "cases"
    id = Column(Integer, primary_key=True)
    message = Column(String)
    urgency = Column(String)

Base.metadata.create_all(engine)
