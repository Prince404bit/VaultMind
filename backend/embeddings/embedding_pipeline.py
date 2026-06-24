from sqlalchemy.orm import Session

from backend.embeddings.embedder import embed_batch
from database.vector_store import insert_vectors
from database.models import Chunk, Embedding
from backend.logger import get_logger

logger = get_logger(__name__)

def run_embedding(document_id: str, db: Session) -> int:
    chunks = db.query(Chunk).filter(Chunk.document_id == document_id).all()
    if not chunks:
        raise ValueError(f"No chunks found for document: {document_id}")

    texts      = [c.text        for c in chunks]
    chunk_ids  = [c.chunk_id    for c in chunks]
    metadatas  = [{"document_id": c.document_id, "page_number": c.page_number} for c in chunks]

    vectors = embed_batch(texts)

    insert_vectors(chunk_ids, vectors, texts, metadatas)

    for chunk_id in chunk_ids:
        existing = db.query(Embedding).filter(Embedding.chunk_id == chunk_id).first()
        if not existing:
            db.add(Embedding(chunk_id=chunk_id, vector_reference=chunk_id))

    db.commit()
    logger.info(f"Embedding complete for doc {document_id}: {len(chunks)} vectors stored")
    return len(chunks)
