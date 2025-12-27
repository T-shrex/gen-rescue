from twilio.rest import Client
import os

_client = Client(
    os.getenv("TWILIO_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)


def send_sos(phone: str, message: str):
    """Send an SMS via Twilio. Returns the message SID or raises on error."""
    msg = _client.messages.create(
        body=message,
        from_=os.getenv("TWILIO_PHONE"),
        to=phone
    )
    return msg.sid
