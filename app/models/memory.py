from pydantic import BaseModel, Field


class MemoryModel(BaseModel):
    id: str | None = None
    workspace_id: str
    scope_type: str
    scope_id: str | None = None
    memory_type: str = "context"
    content: str
    source_refs: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    confidence: float = 0.0
    created_at: str | None = None
    expires_at: str | None = None
