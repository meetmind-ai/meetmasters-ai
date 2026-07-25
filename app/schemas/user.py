from pydantic import BaseModel


class UserOut(BaseModel):
    id: str
    workspace_id: str
    name: str
    email: str
    role: str
    status: str


class UserUpdate(BaseModel):
    name: str | None = None
    role: str | None = None
