from typing import Any


async def run_indexing_job(document_id: str) -> dict[str, Any]:
    return {"document_id": document_id, "status": "completed"}
