import os
import anthropic
from typing import List
from models.schemas import Event


_client = None


def _get_client():
    global _client
    if _client is None:
        _client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    return _client


async def generate_summary(city: str, events: List[Event]) -> str:
    if not events:
        return f"No recent events found for {city}. The area appears calm with no reportable incidents at this time."

    event_lines = []
    for e in events[:15]:
        event_lines.append(f"- [{e.risk_level.upper()}] {e.title}")

    events_text = "\n".join(event_lines)

    user_prompt = f"""City: {city}

Recent events:
{events_text}

Please provide a 3-4 sentence safety briefing for {city} based on these events."""

    try:
        client = _get_client()
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=300,
            system=(
                "You are a safety analyst. Given a list of recent events for a city, "
                "write a concise 3-4 sentence safety briefing. Be factual, neutral, and clear. "
                "End with an overall safety verdict: SAFE, MODERATE, or RISKY."
            ),
            messages=[{"role": "user", "content": user_prompt}],
        )
        return message.content[0].text
    except Exception as e:
        print(f"[ai_engine] Claude API error: {e}")
        high = sum(1 for ev in events if ev.risk_level == "high")
        medium = sum(1 for ev in events if ev.risk_level == "medium")

        if high >= 3:
            verdict = "RISKY"
        elif high >= 1 or medium >= 3:
            verdict = "MODERATE"
        else:
            verdict = "SAFE"

        return (
            f"{city} has {len(events)} recent events in the news feed, "
            f"including {high} high-risk and {medium} medium-risk incidents. "
            f"Review individual events for detailed information. "
            f"Overall safety verdict: {verdict}."
        )
