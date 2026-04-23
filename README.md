# GeoPulse

Real-time location intelligence and safety analysis platform powered by live news feeds and Claude AI.

## Setup

### Backend

```bash
cd backend
pip install -r requirements.txt
# Edit .env and add your ANTHROPIC_API_KEY
uvicorn main:app --reload --port 8000
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Open http://localhost:3000

## Environment Variables

Create `backend/.env`:
```
ANTHROPIC_API_KEY=your_key_here
GNEWS_API_KEY=your_key_here
```

## Architecture

- **Frontend**: Next.js 16 (App Router), TypeScript, Tailwind CSS
- **Backend**: FastAPI, Pydantic, feedparser (Google News RSS)
- **AI**: Anthropic Claude for safety briefing summaries
- **Data**: Real-time Google News RSS feed, keyword-based risk classification
