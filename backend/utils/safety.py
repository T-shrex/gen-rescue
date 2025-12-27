def validate_output(text: str):
    if not text or len(text) < 15:
        return "Please move to a safe location and seek immediate help."

    if "diagnose" in text.lower():
        return "Seek professional medical help immediately."

    return text
