from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from app.api.v1.deps import get_current_user, require_manager_or_admin
from app.db.mongo import db
from app.models.document import DocumentModel
from app.models.user import UserModel
from app.schemas.common import MessageResponse
from app.schemas.document import DocumentOut, DocumentUploadResponse

router = APIRouter()


@router.post("/upload", response_model=DocumentUploadResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile = File(...), current_user: UserModel = Depends(get_current_user)) -> DocumentUploadResponse:
    document_doc = DocumentModel(
        workspace_id=current_user.workspace_id,
        uploaded_by=str(current_user.id),
        filename=file.filename or "upload.bin",
        file_type=(file.filename or "").split(".")[-1].lower(),
        mime_type=file.content_type or "application/octet-stream",
        storage_url=f"/uploads/{file.filename}",
    ).model_dump()
    document_doc["created_at"] = document_doc["updated_at"] = "now"
    result = await db.documents.insert_one(document_doc)
    return DocumentUploadResponse(id=str(result.inserted_id), filename=document_doc["filename"], processing_status=document_doc["processing_status"])


@router.get("", response_model=list[DocumentOut])
async def list_documents(current_user: UserModel = Depends(get_current_user)) -> list[DocumentOut]:
    documents = []
    async for doc in db.documents.find({"workspace_id": current_user.workspace_id}):
        doc["id"] = str(doc["_id"])
        documents.append(DocumentOut(**doc))
    return documents


@router.get("/{id}", response_model=DocumentOut)
async def get_document(id: str, current_user: UserModel = Depends(get_current_user)) -> DocumentOut:
    document = await db.documents.find_one({"_id": id, "workspace_id": current_user.workspace_id})
    if not document:
        raise HTTPException(status_code=404, detail="Document not found")
    document["id"] = str(document["_id"])
    return DocumentOut(**document)


@router.post("/{id}/process", response_model=MessageResponse)
async def process_document(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    await db.documents.update_one({"_id": id, "workspace_id": current_user.workspace_id}, {"$set": {"processing_status": "queued"}})
    return MessageResponse(message="Document processing queued")


@router.get("/{id}/chunks", response_model=list[dict])
async def get_document_chunks(id: str, current_user: UserModel = Depends(get_current_user)) -> list[dict]:
    chunks = []
    async for chunk in db.document_chunks.find({"document_id": id, "workspace_id": current_user.workspace_id}):
        chunk["id"] = str(chunk["_id"])
        chunks.append(chunk)
    return chunks


@router.delete("/{id}", response_model=MessageResponse)
async def delete_document(id: str, current_user: UserModel = Depends(require_manager_or_admin)) -> MessageResponse:
    await db.documents.delete_one({"_id": id, "workspace_id": current_user.workspace_id})
    return MessageResponse(message="Document deleted")
