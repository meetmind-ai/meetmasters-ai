from typing import Any


class AnalyticsService:
    async def build_dashboard(self, workspace_id: str) -> dict[str, Any]:
        return {"workspace_id": workspace_id, "meetings_count": 0}
