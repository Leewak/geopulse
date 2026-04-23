from typing import List
from models.schemas import Event


def calculate_score(events: List[Event]) -> dict:
    base = 100

    for event in events:
        if event.risk_level == "high":
            base -= 20
        elif event.risk_level == "medium":
            base -= 10
        else:
            base -= 2

    score = max(0, base)

    if score >= 80:
        label = "Safe"
    elif score >= 50:
        label = "Moderate"
    else:
        label = "Risky"

    return {"score": score, "label": label}
