from typing import Any


class CitationBuilder:
    def build(self, sources: list[dict[str, Any]]) -> list[dict[str, Any]]:
        return [
            {
                "source_type": source.get("source_type", "unknown"),
                "document_name": source.get("document_name"),
                "meeting_id": source.get("meeting_id"),
                "timestamp": source.get("timestamp"),
                "chunk_id": source.get("chunk_id"),
            }
            for source in sources
        ]
