from fastapi import APIRouter, Depends
from database import SessionLocal
from database.case import RescueCase
from auth.jwt import auth_required
from utils.rate_limit import limiter

router = APIRouter(prefix="/responder")


@router.get("/cases/map", dependencies=[Depends(auth_required)])
@limiter.limit("20/minute")
def get_cases():
    db = SessionLocal()
    cases = db.query(RescueCase).all()
    db.close()
    return cases
