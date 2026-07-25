from typing import Any


async def run_analytics_job(workspace_id: str) -> dict[str, Any]:
    return {"workspace_id": workspace_id, "status": "completed"}
