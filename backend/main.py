from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import os

load_dotenv()

from routers import location, events

app = FastAPI(title="GeoPulse API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(location.router, prefix="/api/location", tags=["location"])
app.include_router(events.router, prefix="/api/events", tags=["events"])


@app.get("/api/health")
async def health():
    return {"status": "ok", "service": "GeoPulse API"}
