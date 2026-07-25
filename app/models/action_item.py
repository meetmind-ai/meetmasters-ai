from pydantic import BaseModel, Field


class ActionItemModel(BaseModel):
    id: str | None = None
    workspace_id: str
    meeting_id: str
    title: str
    description: str | None = None
    owner_user_id: str | None = None
    due_date: str | None = None
    priority: str = "medium"
    status: str = "pending"
    confidence: float | None = None
    source_ref: str | None = None
    created_at: str | None = None
    updated_at: str | None = None
