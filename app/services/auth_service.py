from datetime import datetime, timezone
from typing import Any

from app.core.security import create_token, hash_password, verify_password
from app.db.mongo import db


class AuthService:
    async def register_user(self, payload: dict[str, Any]) -> dict[str, Any]:
        return {"message": "registered"}

    async def login_user(self, email: str, password: str) -> dict[str, Any]:
        user_doc = await db.users.find_one({"email": email})
        if not user_doc or not verify_password(password, user_doc["password_hash"]):
            raise ValueError("Invalid credentials")
        token_payload = {"user_id": str(user_doc["_id"]), "workspace_id": user_doc["workspace_id"], "role": user_doc.get("role", "Employee")}
        access_token = create_token(str(user_doc["_id"]), token_payload, 30)
        refresh_token = create_token(str(user_doc["_id"]), token_payload, 60 * 24 * 7)
        return {"access_token": access_token, "refresh_token": refresh_token, "expires_in": 1800}
