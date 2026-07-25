from pydantic import BaseModel, Field


class MessageResponse(BaseModel):
    message: str


class PaginatedResponse(BaseModel):
    items: list[dict] = Field(default_factory=list)
    total: int
    page: int = 1
    size: int = 20
