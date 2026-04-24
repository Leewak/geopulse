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


async def generate_summary(city: str, events: List[Event], lang: str = "en") -> str:
    if not events:
        if lang == "ar":
            return f"لا توجد أحداث حديثة للإبلاغ عنها في {city}. تبدو المنطقة هادئة في الوقت الحالي."
        return f"No recent events found for {city}. The area appears calm with no reportable incidents at this time."

    event_lines = [f"- [{e.risk_level.upper()}] {e.title}" for e in events[:15]]
    events_text = "\n".join(event_lines)

    system = (
        "You are a safety analyst. Given a list of recent events for a city, "
        "write a concise 3-4 sentence safety briefing. Be factual, neutral, and clear. "
        "End with an overall safety verdict: SAFE, MODERATE, or RISKY."
    )
    if lang == "ar":
        system += (
            " Respond entirely in Arabic. Use formal Modern Standard Arabic (فصحى). "
            "The safety verdict at the end should also be in Arabic: آمن، متوسط، أو محفوف بالمخاطر."
        )

    user_prompt = (
        f"City: {city}\n\nRecent events:\n{events_text}\n\n"
        f"Please provide a 3-4 sentence safety briefing for {city} based on these events."
    )

    try:
        client = _get_client()
        message = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=400,
            system=system,
            messages=[{"role": "user", "content": user_prompt}],
        )
        return message.content[0].text
    except Exception as e:
        print(f"[ai_engine] Claude API error: {e}")
        high   = sum(1 for ev in events if ev.risk_level == "high")
        medium = sum(1 for ev in events if ev.risk_level == "medium")

        if high >= 3:
            verdict_en, verdict_ar = "RISKY", "محفوف بالمخاطر"
        elif high >= 1 or medium >= 3:
            verdict_en, verdict_ar = "MODERATE", "متوسط"
        else:
            verdict_en, verdict_ar = "SAFE", "آمن"

        if lang == "ar":
            return (
                f"تضم {city} {len(events)} حدثاً في خلاصة الأخبار، "
                f"منها {high} حوادث عالية الخطورة و{medium} حوادث متوسطة الخطورة. "
                f"يُرجى مراجعة الأحداث الفردية للحصول على معلومات تفصيلية. "
                f"الحكم العام على السلامة: {verdict_ar}."
            )
        return (
            f"{city} has {len(events)} recent events in the news feed, "
            f"including {high} high-risk and {medium} medium-risk incidents. "
            f"Review individual events for detailed information. "
            f"Overall safety verdict: {verdict_en}."
        )
