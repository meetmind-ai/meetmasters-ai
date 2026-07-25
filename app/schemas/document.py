from pydantic import BaseModel, Field


class DocumentUploadResponse(BaseModel):
    id: str
    filename: str
    processing_status: str


class DocumentOut(BaseModel):
    id: str
    workspace_id: str
    uploaded_by: str
    filename: str
    file_type: str
    mime_type: str
    storage_url: str
    processing_status: str
    metadata: dict = Field(default_factory=dict)
