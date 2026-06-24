from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from database.models import Chunk, Document
from backend.api.auth import get_current_user

router = APIRouter(prefix="/sources")


@router.get("/{doc_id}")
def get_sources(doc_id: str, db: Session = Depends(get_db), user: str = Depends(get_current_user)):
    doc = db.query(Document).filter(Document.id == doc_id).first()
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    chunks = db.query(Chunk).filter(Chunk.document_id == doc_id).all()
    return {
        "document_id": doc_id,
        "filename":    doc.filename,
        "pages":       doc.pages,
        "chunks":      [{"chunk_id": c.chunk_id, "page_number": c.page_number, "text": c.text[:200]} for c in chunks]
    }
