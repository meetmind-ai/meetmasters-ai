from fastapi import APIRouter, Depends, HTTPException, status
from app.api.v1.deps import get_current_user, require_admin
from app.db.mongo import db
from app.models.user import UserModel
from app.schemas.user import UserOut, UserUpdate
from app.schemas.common import PaginatedResponse

router = APIRouter()


@router.get("/me", response_model=UserOut)
async def get_me(current_user: UserModel = Depends(get_current_user)) -> UserOut:
    return UserOut(id=current_user.id, workspace_id=current_user.workspace_id, name=current_user.name, email=current_user.email, role=current_user.role, status=current_user.status)


@router.patch("/me", response_model=UserOut)
async def update_me(payload: UserUpdate, current_user: UserModel = Depends(get_current_user)) -> UserOut:
    update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
    await db.users.update_one({"_id": current_user.id}, {"$set": update_data})
    return UserOut(id=current_user.id, workspace_id=current_user.workspace_id, name=current_user.name, email=current_user.email, role=current_user.role, status=current_user.status)


@router.get("", response_model=PaginatedResponse)
async def list_users(current_user: UserModel = Depends(require_admin)) -> PaginatedResponse:
    users = []
    async for user_doc in db.users.find({"workspace_id": current_user.workspace_id}):
        users.append({
            "id": str(user_doc["_id"]),
            "workspace_id": user_doc["workspace_id"],
            "name": user_doc["name"],
            "email": user_doc["email"],
            "role": user_doc.get("role", "Employee"),
            "status": user_doc.get("status", "active"),
        })
    return PaginatedResponse(items=users, total=len(users))


@router.get("/{id}", response_model=UserOut)
async def get_user(id: str, current_user: UserModel = Depends(require_admin)) -> UserOut:
    user_doc = await db.users.find_one({"_id": id, "workspace_id": current_user.workspace_id})
    if not user_doc:
        raise HTTPException(status_code=404, detail="User not found")
    return UserOut(id=str(user_doc["_id"]), workspace_id=user_doc["workspace_id"], name=user_doc["name"], email=user_doc["email"], role=user_doc.get("role", "Employee"), status=user_doc.get("status", "active"))
