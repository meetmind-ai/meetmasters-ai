from pydantic import BaseModel


class WorkspaceModel(BaseModel):
    id: str | None = None
    name: str
    plan: str = "basic"
    settings: dict = {}
    created_at: str | None = None
    updated_at: str | None = None
