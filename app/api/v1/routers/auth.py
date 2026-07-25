from datetime import datetime, timedelta, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from app.core.exceptions import AuthenticationError
from app.core.security import create_token, decode_token, hash_password, verify_password
from app.db.mongo import db
from app.models.user import UserModel
from app.models.workspace import WorkspaceModel
from app.schemas.auth import ForgotPasswordRequest, LoginRequest, RefreshTokenRequest, RegisterRequest, ResetPasswordRequest, TokenResponse
from app.schemas.common import MessageResponse

router = APIRouter()


@router.post("/register", response_model=TokenResponse, status_code=status.HTTP_201_CREATED)
async def register(payload: RegisterRequest) -> TokenResponse:
    existing = await db.users.find_one({"email": payload.email})
    if existing:
        raise HTTPException(status_code=400, detail="User already exists")

    workspace = WorkspaceModel(name=payload.workspace_name or f"{payload.name}'s Workspace")
    workspace_doc = workspace.model_dump()
    workspace_doc["created_at"] = datetime.now(timezone.utc).isoformat()
    workspace_doc["updated_at"] = workspace_doc["created_at"]
    workspace_result = await db.workspaces.insert_one(workspace_doc)

    user_doc = {
        "workspace_id": str(workspace_result.inserted_id),
        "name": payload.name,
        "email": str(payload.email),
        "password_hash": hash_password(payload.password),
        "role": "Admin",
        "status": "active",
        "created_at": workspace_doc["created_at"],
        "updated_at": workspace_doc["updated_at"],
    }
    user_result = await db.users.insert_one(user_doc)
    user_doc["_id"] = user_result.inserted_id

    access_token = create_token(str(user_result.inserted_id), {"user_id": str(user_result.inserted_id), "workspace_id": user_doc["workspace_id"], "role": "Admin"}, 30)
    refresh_token = create_token(str(user_result.inserted_id), {"user_id": str(user_result.inserted_id), "workspace_id": user_doc["workspace_id"], "role": "Admin"}, 60 * 24 * 7)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token, expires_in=1800)


@router.post("/login", response_model=TokenResponse)
async def login(payload: LoginRequest) -> TokenResponse:
    user_doc = await db.users.find_one({"email": str(payload.email)})
    if not user_doc or not verify_password(payload.password, user_doc["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_token(str(user_doc["_id"]), {"user_id": str(user_doc["_id"]), "workspace_id": user_doc["workspace_id"], "role": user_doc.get("role", "Employee")}, 30)
    refresh_token = create_token(str(user_doc["_id"]), {"user_id": str(user_doc["_id"]), "workspace_id": user_doc["workspace_id"], "role": user_doc.get("role", "Employee")}, 60 * 24 * 7)
    return TokenResponse(access_token=access_token, refresh_token=refresh_token, expires_in=1800)


@router.post("/refresh", response_model=TokenResponse)
async def refresh(payload: RefreshTokenRequest) -> TokenResponse:
    try:
        token_payload = decode_token(payload.refresh_token)
    except Exception as exc:
        raise HTTPException(status_code=401, detail="Invalid refresh token") from exc
    user_id = token_payload["payload"]["user_id"]
    user_doc = await db.users.find_one({"_id": user_id})
    if not user_doc:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    access_token = create_token(str(user_doc["_id"]), {"user_id": str(user_doc["_id"]), "workspace_id": user_doc["workspace_id"], "role": user_doc.get("role", "Employee")}, 30)
    return TokenResponse(access_token=access_token, refresh_token=payload.refresh_token, expires_in=1800)


@router.post("/logout", response_model=MessageResponse)
async def logout() -> MessageResponse:
    return MessageResponse(message="Logged out")


@router.post("/forgot-password", response_model=MessageResponse)
async def forgot_password(payload: ForgotPasswordRequest) -> MessageResponse:
    await db.users.find_one({"email": str(payload.email)})
    return MessageResponse(message="If the account exists, a reset link has been sent")


@router.post("/reset-password", response_model=MessageResponse)
async def reset_password(payload: ResetPasswordRequest) -> MessageResponse:
    return MessageResponse(message="Password reset is not implemented in this scaffold")
