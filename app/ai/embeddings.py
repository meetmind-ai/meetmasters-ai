from typing import Any


class EmbeddingService:
    async def embed_texts(self, texts: list[str]) -> list[list[float]]:
        return [[0.0] * 3 for _ in texts]
