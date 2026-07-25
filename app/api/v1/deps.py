from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.exceptions import AuthenticationError, AuthorizationError
from app.core.security import decode_token
from app.db.mongo import db
from app.models.user import UserModel

bearer_scheme = HTTPBearer(auto_error=False)


async def get_current_user(credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)) -> UserModel:
    if credentials is None or not credentials.credentials:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing authentication token")
    try:
        token_payload = decode_token(credentials.credentials)
    except Exception as exc:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token") from exc

    user_data = await db.users.find_one({"_id": token_payload["payload"]["user_id"]})
    if user_data is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")
    return UserModel(
        id=str(user_data["_id"]),
        workspace_id=user_data["workspace_id"],
        name=user_data["name"],
        email=user_data["email"],
        password_hash=user_data["password_hash"],
        role=user_data.get("role", "Employee"),
        status=user_data.get("status", "active"),
        created_at=str(user_data.get("created_at")),
        updated_at=str(user_data.get("updated_at")),
        last_login_at=str(user_data.get("last_login_at")),
    )


async def require_admin(current_user: UserModel = Depends(get_current_user)) -> UserModel:
    if current_user.role != "Admin":
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin access required")
    return current_user


async def require_manager_or_admin(current_user: UserModel = Depends(get_current_user)) -> UserModel:
    if current_user.role not in {"Admin", "Manager"}:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Manager or Admin access required")
    return current_user
