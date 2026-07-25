from pydantic import BaseModel, Field


class ChatQueryRequest(BaseModel):
    query: str = Field(min_length=1)
    meeting_id: str | None = None
    document_id: str | None = None
    source_type: str | None = None
    user_scope: str | None = None


class ChatQueryResponse(BaseModel):
    answer: str
    citations: list[dict] = Field(default_factory=list)
    confidence: float | None = None
    sources: list[str] = Field(default_factory=list)


class ChatStreamRequest(BaseModel):
    query: str = Field(min_length=1)
