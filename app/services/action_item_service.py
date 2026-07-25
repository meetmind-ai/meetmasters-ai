from typing import Any


class ActionItemService:
    async def extract_action_items(self, meeting_id: str, summary_text: str) -> list[dict[str, Any]]:
        return [{"meeting_id": meeting_id, "title": "Follow-up", "status": "pending"}]
