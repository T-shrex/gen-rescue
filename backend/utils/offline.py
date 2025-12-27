OFFLINE_RULES = {
    "flood": ["Move to higher ground", "Avoid power lines"],
    "fire": ["Stay low", "Cover mouth"]
}


def offline_fallback(disaster: str):
    return OFFLINE_RULES.get(disaster, ["Stay safe"]) 
