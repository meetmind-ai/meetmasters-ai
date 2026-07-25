from pydantic import BaseModel, Field


class MeetingModel(BaseModel):
    id: str | None = None
    workspace_id: str
    title: str
    description: str | None = None
    host_user_id: str
    participant_ids: list[str] = Field(default_factory=list)
    status: str = "scheduled"
    start_time: str | None = None
    end_time: str | None = None
    language: str = "en"
    recording_reference: str | None = None
    transcription_status: str = "pending"
    summary_status: str = "pending"
    action_item_status: str = "pending"
    created_at: str | None = None
    updated_at: str | None = None
