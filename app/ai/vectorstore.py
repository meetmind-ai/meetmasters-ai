from typing import Any


class ChromaVectorStore:
    def __init__(self, persist_directory: str) -> None:
        self.persist_directory = persist_directory

    async def add_documents(self, documents: list[dict[str, Any]]) -> None:
        return None

    async def similarity_search(self, query: str, k: int = 5) -> list[dict[str, Any]]:
        return []
