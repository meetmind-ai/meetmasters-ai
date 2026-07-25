from typing import Any


class DiarizationService:
    async def diarize(self, transcript_segments: list[dict[str, Any]]) -> dict[str, Any]:
        return {"speaker_map": {}, "segments": transcript_segments}
