from typing import Any


async def run_transcription_job(meeting_id: str) -> dict[str, Any]:
    return {"meeting_id": meeting_id, "status": "completed"}
