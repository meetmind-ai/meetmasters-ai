from typing import Any


class RAGService:
    async def answer_query(self, query: str, workspace_id: str, **kwargs: Any) -> dict[str, Any]:
        return {
            "answer": "Grounded answer placeholder",
            "citations": [],
            "confidence": 0.75,
            "sources": [],
        }
