from fastapi import APIRouter, Depends
from app.api.v1.deps import require_admin
from app.models.user import UserModel
from app.schemas.common import MessageResponse

router = APIRouter()


@router.get("/workspace", response_model=dict)
async def workspace_admin(current_user: UserModel = Depends(require_admin)) -> dict:
    return {"workspace_id": current_user.workspace_id, "role": current_user.role}


@router.post("/audit", response_model=MessageResponse)
async def create_audit_event(current_user: UserModel = Depends(require_admin)) -> MessageResponse:
    return MessageResponse(message="Admin audit scaffold")
