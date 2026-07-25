from pydantic import BaseModel, Field


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatModel(BaseModel):
    id: str | None = None
    workspace_id: str
    user_id: str
    title: str | None = None
    messages: list[ChatMessage] = Field(default_factory=list)
    context_refs: list[str] = Field(default_factory=list)
    created_at: str | None = None
    updated_at: str | None = None
