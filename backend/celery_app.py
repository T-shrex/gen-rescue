import os
from celery import Celery

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")

celery = Celery(
    "tasks",
    broker=redis_url,
    backend=redis_url
)


@celery.task
def process_sos(data: dict):
    """Background processing for SOS: transcribe, classify, notify."""
    # Import locally to avoid heavy imports at module load
    from services.audio import model as whisper_model
    from services.urgency import classify_urgency
    from services.sos import send_sos

    # This is an illustrative example; actual whisper usage may differ
    transcript = ""
    try:
        # assume data['audio'] is bytes path or real payload
        transcript = whisper_model.transcribe(data.get("audio_path"))
    except Exception:
        transcript = data.get("text", "")

    urgency = classify_urgency(transcript)

    if urgency == "CRITICAL":
        send_sos(data.get("phone"), "🚨 CRITICAL EMERGENCY")

    return {"transcript": transcript, "urgency": urgency}
