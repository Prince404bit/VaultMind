from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from backend.services.document_service import save_document, get_all_documents, delete_document
from backend.services.versioning_service import get_existing_document, bump_version
from backend.ingestion.pipeline import run_ingestion
from backend.embeddings.embedding_pipeline import run_embedding
from backend.api.auth import get_current_user, require_admin

router = APIRouter(prefix="/documents")


@router.post("/upload")
async def upload_document(file: UploadFile = File(...), db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    file_bytes = await file.read()
    try:
        existing = get_existing_document(file.filename, db)
        if existing:
            doc = bump_version(existing, file_bytes, db)
        else:
            doc = save_document(file_bytes, file.filename, db)

        run_ingestion(doc.id, db)
        run_embedding(doc.id, db)
        return {"message": "Document uploaded and indexed", "document_id": doc.id, "filename": doc.filename, "version": doc.version}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def list_documents(db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    docs = get_all_documents(db)
    return [{"id": d.id, "filename": d.filename, "pages": d.pages, "version": d.version, "created_at": d.created_at} for d in docs]


@router.delete("/{doc_id}")
def remove_document(doc_id: str, db: Session = Depends(get_db), user: str = Depends(require_admin)):
    deleted = delete_document(doc_id, db)
    if not deleted:
        raise HTTPException(status_code=404, detail="Document not found")
    return {"message": "Document deleted", "document_id": doc_id}
