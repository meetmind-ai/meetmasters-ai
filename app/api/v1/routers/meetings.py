from fastapi import APIRouter, Depends, HTTPException, status
from app.api.v1.deps import get_current_user, require_manager_or_admin
from app.db.mongo import db
from app.models.meeting import MeetingModel
from app.models.user import UserModel
from app.schemas.common import MessageResponse
from app.schemas.meeting import MeetingCreate, MeetingOut, MeetingUpdate

router = APIRouter()


@router.post("", response_model=MeetingOut, status_code=status.HTTP_201_CREATED)
async def create_meeting(payload: MeetingCreate, current_user: UserModel = Depends(get_current_user)) -> MeetingOut:
    meeting_doc = MeetingModel(
        workspace_id=current_user.workspace_id,
        title=payload.title,
        description=payload.description,
        host_user_id=str(current_user.id),
        participant_ids=payload.participant_ids,
        start_time=payload.start_time,
        end_time=payload.end_time,
        language=payload.language,
    ).model_dump()
    meeting_doc["created_at"] = meeting_doc["updated_at"] = "now"
    result = await db.meetings.insert_one(meeting_doc)
    meeting_doc["id"] = str(result.inserted_id)
    return MeetingOut(**meeting_doc)


@router.get("", response_model=list[MeetingOut])
async def list_meetings(current_user: UserModel = Depends(get_current_user)) -> list[MeetingOut]:
    meetings = []
    async for meeting_doc in db.meetings.find({"workspace_id": current_user.workspace_id}):
        meeting_doc["id"] = str(meeting_doc["_id"])
        meetings.append(MeetingOut(**meeting_doc))
    return meetings


@router.get("/{id}", response_model=MeetingOut)
async def get_meeting(id: str, current_user: UserModel = Depends(get_current_user)) -> MeetingOut:
    meeting_doc = await db.meetings.find_one({"_id": id, "workspace_id": current_user.workspace_id})
    if not meeting_doc:
        raise HTTPException(status_code=404, detail="Meeting not found")
    meeting_doc["id"] = str(meeting_doc["_id"])
    return MeetingOut(**meeting_doc)


@router.patch("/{id}", response_model=MeetingOut)
async def update_meeting(id: str, payload: MeetingUpdate, current_user: UserModel = Depends(require_manager_or_admin)) -> MeetingOut:
    update_data = {k: v for k, v in payload.model_dump().items() if v is not None}
    await db.meetings.update_one({"_id": id, "workspace_id": current_user.workspace_id}, {"$set": update_data})
    meeting_doc = await db.meetings.find_one({"_id": id, "workspace_id": current_user.workspace_id})
    if not meeting_doc:
        raise HTTPException(status_code=404, detail="Meeting not found")
    meeting_doc["id"] = str(meeting_doc["_id"])
    return MeetingOut(**meeting_doc)


@router.delete("/{id}", response_model=MessageResponse)
async def delete_meeting(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    deleted = await db.meetings.delete_one({"_id": id, "workspace_id": current_user.workspace_id})
    if deleted.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return MessageResponse(message="Meeting deleted")


@router.post("/{id}/start", response_model=MessageResponse)
async def start_meeting(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    await db.meetings.update_one({"_id": id, "workspace_id": current_user.workspace_id}, {"$set": {"status": "live"}})
    return MessageResponse(message="Meeting started")


@router.post("/{id}/end", response_model=MessageResponse)
async def end_meeting(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    await db.meetings.update_one({"_id": id, "workspace_id": current_user.workspace_id}, {"$set": {"status": "ended"}})
    return MessageResponse(message="Meeting ended")


@router.post("/{id}/upload-audio", response_model=MessageResponse)
async def upload_audio(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    return MessageResponse(message="Audio upload accepted")


@router.get("/{id}/transcript", response_model=dict)
async def get_transcript(id: str, current_user: UserModel = Depends(get_current_user)) -> dict:
    transcript = await db.transcripts.find_one({"meeting_id": id, "workspace_id": current_user.workspace_id})
    if not transcript:
        return {"meeting_id": id, "segments": []}
    transcript["id"] = str(transcript["_id"])
    return transcript


@router.get("/{id}/summary", response_model=dict)
async def get_summary(id: str, current_user: UserModel = Depends(get_current_user)) -> dict:
    summary = await db.summaries.find_one({"meeting_id": id, "workspace_id": current_user.workspace_id})
    if not summary:
        return {"meeting_id": id, "summary_text": ""}
    summary["id"] = str(summary["_id"])
    return summary


@router.post("/{id}/generate-summary", response_model=MessageResponse)
async def generate_summary(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    return MessageResponse(message="Summary generation queued")


@router.post("/{id}/generate-followup", response_model=MessageResponse)
async def generate_followup(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    return MessageResponse(message="Follow-up generation queued")


@router.post("/{id}/extract-actions", response_model=MessageResponse)
async def extract_actions(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    return MessageResponse(message="Action extraction queued")
