from fastapi import APIRouter, Depends, HTTPException
from app.api.v1.deps import get_current_user
from app.db.mongo import db
from app.models.memory import MemoryModel
from app.models.user import UserModel
from app.schemas.memory import MemoryOut, MemorySearchRequest, MemoryWriteRequest

router = APIRouter()


@router.post("/write", response_model=MemoryOut)
async def write_memory(payload: MemoryWriteRequest, current_user: UserModel = Depends(get_current_user)) -> MemoryOut:
    memory_doc = MemoryModel(
        workspace_id=current_user.workspace_id,
        scope_type=payload.scope_type,
        scope_id=payload.scope_id,
        memory_type=payload.memory_type,
        content=payload.content,
        source_refs=payload.source_refs,
        tags=payload.tags,
        confidence=0.8,
    ).model_dump()
    memory_doc["created_at"] = memory_doc["expires_at"] = "now"
    result = await db.memories.insert_one(memory_doc)
    memory_doc["id"] = str(result.inserted_id)
    return MemoryOut(**memory_doc)


@router.get("/search", response_model=list[MemoryOut])
async def search_memory(payload: MemorySearchRequest, current_user: UserModel = Depends(get_current_user)) -> list[MemoryOut]:
    memories = []
    async for memory_doc in db.memories.find({"workspace_id": current_user.workspace_id}):
        memory_doc["id"] = str(memory_doc["_id"])
        memories.append(MemoryOut(**memory_doc))
    return memories


@router.get("/user/{id}", response_model=list[MemoryOut])
async def user_memories(id: str, current_user: UserModel = Depends(get_current_user)) -> list[MemoryOut]:
    memories = []
    async for memory_doc in db.memories.find({"workspace_id": current_user.workspace_id, "scope_id": id}):
        memory_doc["id"] = str(memory_doc["_id"])
        memories.append(MemoryOut(**memory_doc))
    return memories


@router.delete("/{id}", response_model=dict)
async def delete_memory(id: str, current_user: UserModel = Depends(get_current_user)) -> dict:
    await db.memories.delete_one({"_id": id, "workspace_id": current_user.workspace_id})
    return {"message": "Memory deleted"}
