def classify_urgency(text: str):
    critical_keywords = [
        "trapped", "bleeding", "fire", "flood",
        "collapse", "injured", "help"
    ]

    score = sum(1 for k in critical_keywords if k in (text or "").lower())

    if score >= 3:
        return "CRITICAL"
    elif score >= 1:
        return "HIGH"
    else:
        return "MEDIUM"


# backwards-compatible alias
def classify(text: str):
    return classify_urgency(text)
