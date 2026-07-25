from pydantic import BaseModel, Field


class MemoryWriteRequest(BaseModel):
    content: str = Field(min_length=1)
    scope_type: str = "workspace"
    scope_id: str | None = None
    memory_type: str = "context"
    tags: list[str] = Field(default_factory=list)
    source_refs: list[str] = Field(default_factory=list)
    expires_at: str | None = None


class MemorySearchRequest(BaseModel):
    query: str = Field(min_length=1)
    workspace_id: str | None = None
    user_scope: str | None = None


class MemoryOut(BaseModel):
    id: str
    workspace_id: str
    content: str
    scope_type: str
    scope_id: str | None = None
    memory_type: str
    source_refs: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    confidence: float
    created_at: str | None = None
    expires_at: str | None = None
