from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_events():
    return {"events": [], "message": "Use /api/location/{city} for full event data."}
