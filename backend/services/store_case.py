from database.db import SessionLocal
from database.models import SOSCase


def save_case(data: dict):
    db = SessionLocal()
    case = SOSCase(**data)
    db.add(case)
    db.commit()
    db.refresh(case)
    db.close()
    return case
