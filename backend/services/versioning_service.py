import os
from sqlalchemy.orm import Session
from datetime import datetime

from database.models import Document, Chunk, Embedding
from database.vector_store import delete_vectors
from backend.logger import get_logger

logger = get_logger(__name__)


def get_existing_document(filename: str, db: Session) -> Document:
    return db.query(Document).filter(Document.filename == filename).first()


def bump_version(doc: Document, file_bytes: bytes, db: Session) -> Document:
    # delete old chunks + vectors
    chunks    = db.query(Chunk).filter(Chunk.document_id == doc.id).all()
    chunk_ids = [c.chunk_id for c in chunks]

    if chunk_ids:
        delete_vectors(chunk_ids)

    for chunk in chunks:
        db.delete(chunk)

    # overwrite file on disk
    with open(doc.file_path, "wb") as f:
        f.write(file_bytes)

    doc.version    = doc.version + 1
    doc.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(doc)

    logger.info(f"Document versioned: {doc.filename} → v{doc.version}")
    return doc


def get_document_version(doc_id: str, db: Session) -> int:
    doc = db.query(Document).filter(Document.id == doc_id).first()
    return doc.version if doc else 0
