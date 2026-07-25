from typing import Any


class TranscriptionService:
    async def create_transcription_job(self, meeting_id: str) -> dict[str, Any]:
        return {"meeting_id": meeting_id, "status": "queued"}
