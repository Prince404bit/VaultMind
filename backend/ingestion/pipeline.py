from sqlalchemy.orm import Session

from backend.ingestion.extractor import extract_text
from backend.ingestion.chunker import chunk_document
from backend.services.document_service import get_document_by_id
from database.models import Chunk as ChunkModel, Document
from backend.logger import get_logger

logger = get_logger(__name__)


def run_ingestion(document_id: str, db: Session) -> int:
    doc: Document = get_document_by_id(document_id, db)
    if not doc:
        raise ValueError(f"Document not found: {document_id}")

    # Step 1: Extract text
    extracted = extract_text(doc.file_path, doc.id, doc.filename)

    # Step 2: Update page count
    doc.pages = extracted.total_pages
    db.commit()

    # Step 3: Chunk the text
    chunks = chunk_document(extracted)

    # Step 4: Save chunks to DB
    for chunk in chunks:
        db_chunk = ChunkModel(
            chunk_id=chunk.chunk_id,
            document_id=chunk.document_id,
            page_number=chunk.page_number,
            text=chunk.text
        )
        db.add(db_chunk)

    db.commit()
    logger.info(f"Ingestion complete for doc {document_id}: {len(chunks)} chunks saved")
    return len(chunks)
