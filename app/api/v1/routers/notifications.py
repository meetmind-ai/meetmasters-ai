from fastapi import APIRouter, Depends
from app.api.v1.deps import get_current_user
from app.db.mongo import db
from app.models.user import UserModel
from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("")
async def list_notifications(current_user: UserModel = Depends(get_current_user)) -> list[dict]:
    notifications = []
    async for item in db.notifications.find({"workspace_id": current_user.workspace_id, "user_id": str(current_user.id)}):
        item["id"] = str(item["_id"])
        notifications.append(item)
    return notifications


@router.post("/{id}/read", response_model=MessageResponse)
async def mark_notification_read(id: str, current_user: UserModel = Depends(get_current_user)) -> MessageResponse:
    await db.notifications.update_one({"_id": id, "workspace_id": current_user.workspace_id, "user_id": str(current_user.id)}, {"$set": {"read_at": "now"}})
    return MessageResponse(message="Notification marked as read")


@router.post("/schedule", response_model=MessageResponse)
async def schedule_notification(current_user: UserModel = Depends(get_current_user)) -> MessageResponse:
    return MessageResponse(message="Reminder scheduled")
