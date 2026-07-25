from typing import Any


class OCRService:
    async def extract_text(self, file_path: str) -> dict[str, Any]:
        return {"text": "OCR output placeholder", "pages": 1}
