HIGH_KEYWORDS = [
    "shooting", "murder", "bomb", "explosion", "attack", "violence", "terror",
    "fire", "armed", "stabbing", "robbery", "gunshot", "killed", "dead", "fatally",
    "hostage", "riot", "arson", "blaze", "gunman", "homicide"
]

MEDIUM_KEYWORDS = [
    "accident", "crash", "flood", "protest", "arrest", "theft", "collision",
    "injury", "emergency", "storm", "hurricane", "earthquake", "injured",
    "wounded", "suspect", "chase", "investigation", "missing", "evacuation"
]

FIRE_KEYWORDS = ["fire", "blaze", "arson", "wildfire", "flames", "burning"]
CRIME_KEYWORDS = [
    "shooting", "murder", "robbery", "theft", "stabbing", "homicide", "gunshot",
    "arrest", "suspect", "hostage", "attack", "violence"
]
ACCIDENT_KEYWORDS = ["crash", "accident", "collision", "injury", "injured", "wounded"]
WEATHER_KEYWORDS = ["flood", "storm", "hurricane", "earthquake", "tornado", "blizzard", "wildfire"]


def classify_event(title: str, description: str) -> dict:
    text = f"{title} {description}".lower()

    if any(k in text for k in FIRE_KEYWORDS):
        category = "fire"
    elif any(k in text for k in CRIME_KEYWORDS):
        category = "crime"
    elif any(k in text for k in ACCIDENT_KEYWORDS):
        category = "accident"
    elif any(k in text for k in WEATHER_KEYWORDS):
        category = "weather"
    else:
        category = "event"

    if any(k in text for k in HIGH_KEYWORDS):
        risk_level = "high"
    elif any(k in text for k in MEDIUM_KEYWORDS):
        risk_level = "medium"
    else:
        risk_level = "low"

    return {"risk_level": risk_level, "category": category}
