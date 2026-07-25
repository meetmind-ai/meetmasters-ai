from typing import Any


async def run_diarization_job(transcript_id: str) -> dict[str, Any]:
    return {"transcript_id": transcript_id, "status": "completed"}
