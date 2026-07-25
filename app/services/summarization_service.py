from typing import Any


class SummarizationService:
    async def summarize_meeting(self, meeting_id: str, transcript: str) -> dict[str, Any]:
        return {
            "summary_text": "Summary placeholder",
            "minutes": "Minutes placeholder",
            "decisions": [],
            "risks": [],
        }
