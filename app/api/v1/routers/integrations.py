from fastapi import APIRouter, Depends
from app.api.v1.deps import get_current_user
from app.models.user import UserModel
from app.schemas.common import MessageResponse

router = APIRouter()


@router.post("/connect", response_model=MessageResponse)
async def connect_integration(current_user: UserModel = Depends(get_current_user)) -> MessageResponse:
    return MessageResponse(message="Integration connection scaffold")


@router.post("/disconnect", response_model=MessageResponse)
async def disconnect_integration(current_user: UserModel = Depends(get_current_user)) -> MessageResponse:
    return MessageResponse(message="Integration disconnected")


@router.get("", response_model=list[dict])
async def list_integrations(current_user: UserModel = Depends(get_current_user)) -> list[dict]:
    return []


@router.post("/sync", response_model=MessageResponse)
async def sync_integration(current_user: UserModel = Depends(get_current_user)) -> MessageResponse:
    return MessageResponse(message="Integration sync queued")
