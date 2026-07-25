from fastapi import APIRouter, Depends
from app.api.v1.deps import get_current_user
from app.db.mongo import db
from app.models.chat import ChatMessage, ChatModel
from app.models.user import UserModel
from app.schemas.chat import ChatQueryRequest, ChatQueryResponse, ChatStreamRequest

router = APIRouter()


@router.post("/query", response_model=ChatQueryResponse)
async def chat_query(payload: ChatQueryRequest, current_user: UserModel = Depends(get_current_user)) -> ChatQueryResponse:
    await db.chats.insert_one({
        "workspace_id": current_user.workspace_id,
        "user_id": str(current_user.id),
        "title": payload.query[:40],
        "messages": [{"role": "user", "content": payload.query}],
        "context_refs": [],
        "created_at": "now",
        "updated_at": "now",
    })
    return ChatQueryResponse(answer="This is a scaffolded RAG response with citations omitted for now.", citations=[], confidence=0.7, sources=[])


@router.post("/stream")
async def stream_chat(payload: ChatStreamRequest, current_user: UserModel = Depends(get_current_user)) -> dict:
    return {"answer": "Streaming scaffold", "status": "queued"}


@router.get("/history", response_model=list[dict])
async def chat_history(current_user: UserModel = Depends(get_current_user)) -> list[dict]:
    chats = []
    async for chat in db.chats.find({"workspace_id": current_user.workspace_id, "user_id": str(current_user.id)}):
        chat["id"] = str(chat["_id"])
        chats.append(chat)
    return chats


@router.post("/voice-query", response_model=ChatQueryResponse)
async def voice_query(current_user: UserModel = Depends(get_current_user)) -> ChatQueryResponse:
    return ChatQueryResponse(answer="Voice query scaffold", citations=[], confidence=0.6, sources=[])
