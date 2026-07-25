from typing import Any

from app.db.mongo import db


class DocumentService:
    async def process_document(self, document_id: str) -> dict[str, Any]:
        await db.documents.update_one({"_id": document_id}, {"$set": {"processing_status": "processed"}})
        return {"document_id": document_id, "status": "processed"}
