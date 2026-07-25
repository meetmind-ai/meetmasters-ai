from pydantic import BaseModel, Field


class AnalyticsDashboard(BaseModel):
    meetings_count: int
    participation_score: float
    action_items_completion_rate: float
    overdue_action_items: int
    team_activity: dict = Field(default_factory=dict)
    document_usage: dict = Field(default_factory=dict)
    summary_generation_frequency: dict = Field(default_factory=dict)
    rag_query_volume: dict = Field(default_factory=dict)
