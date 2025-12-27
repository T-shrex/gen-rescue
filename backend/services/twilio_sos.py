from twilio.rest import Client
import os

client = Client(
    os.getenv("TWILIO_SID"),
    os.getenv("TWILIO_AUTH_TOKEN")
)

FROM = os.getenv("TWILIO_PHONE")
TO = os.getenv("EMERGENCY_PHONE")


def send_sms_alert(message: str):
    msg = client.messages.create(
        body=message,
        from_=FROM,
        to=TO
    )
    return msg.sid
