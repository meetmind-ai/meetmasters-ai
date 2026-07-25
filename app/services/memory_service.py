from typing import Any

from app.db.mongo import db


class MemoryService:
    async def write_memory(self, payload: dict[str, Any]) -> dict[str, Any]:
        result = await db.memories.insert_one(payload)
        return {"id": str(result.inserted_id)}
