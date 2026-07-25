from typing import Any
from pydantic import BaseModel, Field


class UserModel(BaseModel):
    id: str | None = None
    workspace_id: str
    name: str
    email: str
    password_hash: str
    role: str = "Employee"
    status: str = "active"
    created_at: str | None = None
    updated_at: str | None = None
    last_login_at: str | None = None

    class Config:
        arbitrary_types_allowed = True
