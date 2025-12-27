def send_sos(latitude: float, longitude: float, urgency: str):
    return {
        "action": "SOS_SENT",
        "lat": latitude,
        "lng": longitude,
        "urgency": urgency
    }


def notify_responder(case_id: int):
    return {
        "action": "RESPONDER_NOTIFIED",
        "case_id": case_id
    }

