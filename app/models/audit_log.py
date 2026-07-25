from pydantic import BaseModel, Field


class AuditLogModel(BaseModel):
    id: str | None = None
    workspace_id: str
    actor_user_id: str
    action: str
    resource_type: str
    resource_id: str | None = None
    metadata: dict = Field(default_factory=dict)
    created_at: str | None = None
