from fastapi import Request, APIRouter, Depends
from services.urgency import classify_urgency
from services.store_case import save_case
from utils.auth import verify_api_key
from utils.rate_limit import limiter
from schemas.sos import SOSPayload

router = APIRouter()

@router.post("/sos")
@limiter.limit("2/minute")
async def sos_handler(
    request: Request,                 # 🔥 REQUIRED for slowapi
    payload: SOSPayload,
    auth=Depends(verify_api_key)       # 🔐 API/JWT auth
):
    urgency = classify_urgency(payload.text)

    case = save_case({
        "transcript": payload.text,
        "summary": payload.summary,
        "urgency": urgency,
        "latitude": payload.lat,
        "longitude": payload.lng
    })

    return {
        "status": "received",
        "case_id": case.id,
        "urgency": urgency
    }
