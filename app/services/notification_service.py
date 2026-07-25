from typing import Any

from app.db.mongo import db


class NotificationService:
    async def schedule_notification(self, payload: dict[str, Any]) -> dict[str, Any]:
        result = await db.notifications.insert_one(payload)
        return {"id": str(result.inserted_id)}
