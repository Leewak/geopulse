from pydantic import BaseModel
from typing import Optional, List


class Event(BaseModel):
    id: str
    title: str
    description: str
    source: str
    timestamp: str
    category: str
    risk_level: str
    lat: Optional[float] = None
    lng: Optional[float] = None
    url: Optional[str] = None


class LocationReport(BaseModel):
    city: str
    country: str
    lat: float
    lng: float
    safety_score: int
    safety_label: str
    events: List[Event]
    ai_summary: str
    high_count: int
    medium_count: int
    low_count: int
    updated_at: str
