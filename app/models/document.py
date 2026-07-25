from pydantic import BaseModel, Field


class DocumentModel(BaseModel):
    id: str | None = None
    workspace_id: str
    uploaded_by: str
    filename: str
    file_type: str
    mime_type: str
    storage_url: str
    ocr_text: str | None = None
    extracted_text: str | None = None
    processing_status: str = "pending"
    metadata: dict = Field(default_factory=dict)
    created_at: str | None = None
    updated_at: str | None = None
