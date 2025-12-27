from fastapi import FastAPI
from api.routes import router as main_router
from api.responder import router as responder_router
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from utils.rate_limit import limiter

app = FastAPI(title="AI Emergency & Recommendation Backend")

app.add_middleware(SlowAPIMiddleware)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.include_router(main_router)
app.include_router(responder_router)


@app.get("/")
def health():
    return {"status": "Backend running successfully"}
