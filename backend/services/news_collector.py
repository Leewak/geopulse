import feedparser
import httpx
from urllib.parse import quote
from datetime import datetime
import hashlib


async def fetch_news(city: str) -> list[dict]:
    results = []

    try:
        encoded = quote(f"{city} news")
        url = f"https://news.google.com/rss/search?q={encoded}&hl=en&gl=US&ceid=US:en"

        async with httpx.AsyncClient(timeout=15.0, follow_redirects=True) as client:
            resp = await client.get(url)
            resp.raise_for_status()
            feed = feedparser.parse(resp.text)

        for entry in feed.entries[:20]:
            title = entry.get("title", "")
            summary = entry.get("summary", "")
            source = entry.get("source", {}).get("title", "Google News") if hasattr(entry.get("source", {}), "get") else "Google News"
            link = entry.get("link", "")

            published = entry.get("published", "")
            try:
                ts = datetime(*entry.published_parsed[:6]).isoformat() if entry.get("published_parsed") else datetime.utcnow().isoformat()
            except Exception:
                ts = datetime.utcnow().isoformat()

            uid = hashlib.md5(f"{title}{ts}".encode()).hexdigest()[:12]

            results.append({
                "id": uid,
                "title": title,
                "description": summary,
                "source": source,
                "published_at": ts,
                "url": link,
            })

    except Exception as e:
        print(f"[news_collector] RSS fetch failed: {e}")

    if not results:
        results = _fallback_events(city)

    return results


def _fallback_events(city: str) -> list[dict]:
    from datetime import datetime
    ts = datetime.utcnow().isoformat()
    return [
        {
            "id": "fallback_001",
            "title": f"No live news data available for {city}",
            "description": "Could not retrieve real-time news. This may be a network issue or the city has no recent coverage.",
            "source": "GeoPulse",
            "published_at": ts,
            "url": "",
        }
    ]
