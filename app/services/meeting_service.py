from typing import Any

from app.db.mongo import db


class MeetingService:
    async def create_meeting(self, payload: dict[str, Any]) -> dict[str, Any]:
        result = await db.meetings.insert_one(payload)
        return {"id": str(result.inserted_id)}
