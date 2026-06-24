import os
import shutil
from datetime import datetime
from sqlalchemy.orm import Session

from database.models import Document
from backend.config import config
from backend.logger import get_logger

logger = get_logger(__name__)
UPLOAD_DIR = config["documents"]["upload_dir"]
ALLOWED_EXTENSIONS = config["documents"]["allowed_extensions"]
MAX_FILE_SIZE_MB = config["documents"]["max_file_size_mb"]

os.makedirs(UPLOAD_DIR, exist_ok=True)


def is_allowed_file(filename: str) -> bool:
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTENSIONS


def is_allowed_size(file_path: str) -> bool:
    size_mb = os.path.getsize(file_path) / (1024 * 1024)
    return size_mb <= MAX_FILE_SIZE_MB


def save_document(file_bytes: bytes, filename: str, db: Session) -> Document:
    if not is_allowed_file(filename):
        raise ValueError(f"File type not allowed: {filename}")

    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(file_bytes)

    if not is_allowed_size(file_path):
        os.remove(file_path)
        raise ValueError(f"File exceeds max size of {MAX_FILE_SIZE_MB}MB")

    doc = Document(
        filename=filename,
        file_path=file_path,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(doc)
    db.commit()
    db.refresh(doc)
    logger.info(f"Document saved: {filename} (id={doc.id})")
    return doc


def get_all_documents(db: Session) -> list:
    return db.query(Document).all()


def get_document_by_id(doc_id: str, db: Session) -> Document:
    return db.query(Document).filter(Document.id == doc_id).first()


def delete_document(doc_id: str, db: Session) -> bool:
    doc = get_document_by_id(doc_id, db)
    if not doc:
        return False
    if os.path.exists(doc.file_path):
        os.remove(doc.file_path)
    db.delete(doc)
    db.commit()
    logger.info(f"Document deleted: {doc_id}")
    return True
