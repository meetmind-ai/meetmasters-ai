from typing import Any

from app.core.config import get_settings

settings = get_settings()

try:
    from motor.motor_asyncio import AsyncIOMotorClient
except ImportError:  # pragma: no cover - fallback for minimal environments
    AsyncIOMotorClient = None


class InMemoryCursor:
    def __init__(self, documents: list[dict[str, Any]]) -> None:
        self._documents = documents

    def __aiter__(self):
        self._index = 0
        return self

    async def __anext__(self) -> dict[str, Any]:
        if self._index >= len(self._documents):
            raise StopAsyncIteration
        document = self._documents[self._index]
        self._index += 1
        return document


class InMemoryCollection:
    def __init__(self, name: str) -> None:
        self.name = name
        self._documents: list[dict[str, Any]] = []

    async def find_one(self, filter_: dict[str, Any]) -> dict[str, Any] | None:
        return self._match(filter_, self._documents)

    async def insert_one(self, document: dict[str, Any]) -> Any:
        document = dict(document)
        document.setdefault("_id", f"{self.name}-{len(self._documents) + 1}")
        self._documents.append(document)
        return type("InsertResult", (), {"inserted_id": document["_id"]})()

    async def update_one(self, filter_: dict[str, Any], update: dict[str, Any]) -> Any:
        for document in self._documents:
            if self._match(filter_, document):
                for key, value in update.get("$set", {}).items():
                    document[key] = value
                return type("UpdateResult", (), {"matched_count": 1, "modified_count": 1})()
        return type("UpdateResult", (), {"matched_count": 0, "modified_count": 0})()

    async def delete_one(self, filter_: dict[str, Any]) -> Any:
        for index, document in enumerate(self._documents):
            if self._match(filter_, document):
                del self._documents[index]
                return type("DeleteResult", (), {"deleted_count": 1})()
        return type("DeleteResult", (), {"deleted_count": 0})()

    async def count_documents(self, filter_: dict[str, Any] | None = None) -> int:
        if filter_ is None:
            return len(self._documents)
        return sum(1 for document in self._documents if self._match(filter_, document))

    def find(self, filter_: dict[str, Any] | None = None):
        documents = self._documents if filter_ is None else [document for document in self._documents if self._match(filter_, document)]
        return InMemoryCursor(documents)

    @staticmethod
    def _match(filter_: dict[str, Any], document: dict[str, Any]) -> bool:
        if not isinstance(document, dict):
            return False
        for key, value in filter_.items():
            if document.get(key) != value:
                return False
        return True


class InMemoryDatabase:
    def __init__(self) -> None:
        self.users = InMemoryCollection("users")
        self.workspaces = InMemoryCollection("workspaces")
        self.meetings = InMemoryCollection("meetings")
        self.transcripts = InMemoryCollection("transcripts")
        self.documents = InMemoryCollection("documents")
        self.document_chunks = InMemoryCollection("document_chunks")
        self.summaries = InMemoryCollection("summaries")
        self.action_items = InMemoryCollection("action_items")
        self.memories = InMemoryCollection("memories")
        self.chats = InMemoryCollection("chats")
        self.notifications = InMemoryCollection("notifications")
        self.audit_logs = InMemoryCollection("audit_logs")


client: Any | None = None

db: Any = InMemoryDatabase()


async def connect_to_mongo() -> None:
    global client, db
    if AsyncIOMotorClient is None:
        db = InMemoryDatabase()
        client = None
        return

    try:
        client = AsyncIOMotorClient(settings.mongo_uri)
        db = client[settings.mongo_db]
    except Exception:
        db = InMemoryDatabase()
        client = None


async def close_mongo_connection() -> None:
    global client
    if client is not None:
        client.close()
        client = None
