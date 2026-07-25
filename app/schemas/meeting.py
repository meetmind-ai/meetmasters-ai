from pydantic import BaseModel, Field


class MeetingCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = None
    participant_ids: list[str] = Field(default_factory=list)
    start_time: str | None = None
    end_time: str | None = None
    language: str = "en"


class MeetingUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: str | None = None
    participant_ids: list[str] | None = None
    start_time: str | None = None
    end_time: str | None = None
    language: str | None = None


class MeetingOut(BaseModel):
    id: str
    workspace_id: str
    title: str
    description: str | None = None
    host_user_id: str
    participant_ids: list[str] = Field(default_factory=list)
    status: str
    start_time: str | None = None
    end_time: str | None = None
    language: str
    recording_reference: str | None = None
    transcription_status: str
    summary_status: str
    action_item_status: str
