from typing import Any


class RetrievalService:
    async def retrieve(self, query: str, workspace_id: str, **kwargs: Any) -> list[dict[str, Any]]:
        return []
