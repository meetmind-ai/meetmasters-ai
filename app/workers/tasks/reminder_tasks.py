from typing import Any


async def run_reminder_job(notification_id: str) -> dict[str, Any]:
    return {"notification_id": notification_id, "status": "completed"}
