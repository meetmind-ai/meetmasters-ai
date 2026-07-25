from pydantic import BaseModel, Field


class NotificationModel(BaseModel):
    id: str | None = None
    workspace_id: str
    user_id: str
    type: str
    title: str
    payload: dict = Field(default_factory=dict)
    status: str = "pending"
    scheduled_for: str | None = None
    read_at: str | None = None
    created_at: str | None = None
