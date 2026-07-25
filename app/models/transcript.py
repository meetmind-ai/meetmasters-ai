from pydantic import BaseModel, Field


class TranscriptSegment(BaseModel):
    start: float
    end: float
    text: str
    speaker: str | None = None
    confidence: float | None = None


class TranscriptModel(BaseModel):
    id: str | None = None
    meeting_id: str
    workspace_id: str
    segments: list[TranscriptSegment] = Field(default_factory=list)
    speaker_map: dict[str, str] = Field(default_factory=dict)
    raw_text: str = ""
    translated_text: str | None = None
    confidence: float | None = None
    created_at: str | None = None
