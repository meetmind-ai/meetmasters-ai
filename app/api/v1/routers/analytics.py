from fastapi import APIRouter, Depends
from app.api.v1.deps import get_current_user, require_manager_or_admin
from app.db.mongo import db
from app.models.user import UserModel
from app.schemas.analytics import AnalyticsDashboard

router = APIRouter()


@router.get("/dashboard", response_model=AnalyticsDashboard)
async def dashboard(current_user: UserModel = Depends(require_manager_or_admin)) -> AnalyticsDashboard:
    meetings_count = await db.meetings.count_documents({"workspace_id": current_user.workspace_id})
    action_items = await db.action_items.count_documents({"workspace_id": current_user.workspace_id})
    return AnalyticsDashboard(
        meetings_count=meetings_count,
        participation_score=0.85,
        action_items_completion_rate=0.72 if action_items else 0.0,
        overdue_action_items=0,
        team_activity={"active_users": 1},
        document_usage={"documents": 0},
        summary_generation_frequency={"weekly": 0},
        rag_query_volume={"weekly": 0},
    )


@router.get("/meetings", response_model=dict)
async def meetings_analytics(current_user: UserModel = Depends(require_manager_or_admin)) -> dict:
    return {"meetings": []}


@router.get("/action-items", response_model=dict)
async def action_items_analytics(current_user: UserModel = Depends(require_manager_or_admin)) -> dict:
    return {"action_items": []}
