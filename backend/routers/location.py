from fastapi import APIRouter, HTTPException, Query
from datetime import datetime
from models.schemas import Event, LocationReport
from services.news_collector import fetch_news
from services.classifier import classify_event
from services.safety_scorer import calculate_score
from services.ai_engine import generate_summary

router = APIRouter()

CITY_COORDS = {
    "dubai":    (25.2048,   55.2708,  "UAE"),
    "tokyo":    (35.6762,  139.6503,  "Japan"),
    "paris":    (48.8566,    2.3522,  "France"),
    "new york": (40.7128,  -74.0060,  "USA"),
    "london":   (51.5074,   -0.1278,  "UK"),
    "bangkok":  (13.7563,  100.5018,  "Thailand"),
    "sydney":  (-33.8688,  151.2093,  "Australia"),
    "toronto":  (43.6532,  -79.3832,  "Canada"),
    "berlin":   (52.5200,   13.4050,  "Germany"),
    "singapore": (1.3521,  103.8198,  "Singapore"),
}


def _get_coords(city: str) -> tuple:
    key = city.lower()
    for name, (lat, lng, country) in CITY_COORDS.items():
        if name in key or key in name:
            return lat, lng, country
    return 0.0, 0.0, "Unknown"


@router.get("/{city}", response_model=LocationReport)
async def get_location_report(city: str, lang: str = Query("en")):
    try:
        raw_news = await fetch_news(city)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Failed to fetch news: {e}")

    events: list[Event] = []
    for item in raw_news:
        classification = classify_event(item["title"], item.get("description", ""))
        events.append(Event(
            id=item["id"],
            title=item["title"],
            description=item.get("description", ""),
            source=item.get("source", "Unknown"),
            timestamp=item.get("published_at", datetime.utcnow().isoformat()),
            category=classification["category"],
            risk_level=classification["risk_level"],
            url=item.get("url"),
        ))

    score_result = calculate_score(events)
    summary = await generate_summary(city, events, lang=lang)

    lat, lng, country = _get_coords(city)

    high_count   = sum(1 for e in events if e.risk_level == "high")
    medium_count = sum(1 for e in events if e.risk_level == "medium")
    low_count    = sum(1 for e in events if e.risk_level == "low")

    return LocationReport(
        city=city.title(),
        country=country,
        lat=lat,
        lng=lng,
        safety_score=score_result["score"],
        safety_label=score_result["label"],
        events=events,
        ai_summary=summary,
        high_count=high_count,
        medium_count=medium_count,
        low_count=low_count,
        updated_at=datetime.utcnow().isoformat(),
    )
