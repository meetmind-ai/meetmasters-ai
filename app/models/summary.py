from pydantic import BaseModel, Field


class SummaryModel(BaseModel):
    id: str | None = None
    meeting_id: str
    workspace_id: str
    summary_text: str
    minutes: str | None = None
    decisions: list[str] = Field(default_factory=list)
    risks: list[str] = Field(default_factory=list)
    created_by: str
    created_at: str | None = None
