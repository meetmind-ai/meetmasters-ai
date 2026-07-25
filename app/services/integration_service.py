from typing import Any


class IntegrationService:
    async def connect(self, provider: str, payload: dict[str, Any]) -> dict[str, Any]:
        return {"provider": provider, "status": "connected"}
