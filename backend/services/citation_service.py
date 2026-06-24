from dataclasses import dataclass
from typing import List
from backend.retrieval.retriever import RetrievedChunk


@dataclass
class Citation:
    chunk_id:    str
    document_id: str
    page_number: int
    score:       float


def build_citations(chunks: List[RetrievedChunk]) -> List[Citation]:
    seen = set()
    citations = []
    for chunk in chunks:
        key = (chunk.document_id, chunk.page_number)
        if key not in seen:
            seen.add(key)
            citations.append(Citation(
                chunk_id=chunk.chunk_id,
                document_id=chunk.document_id,
                page_number=chunk.page_number,
                score=chunk.score
            ))
    return citations


def format_citations(citations: List[Citation], db) -> List[dict]:
    from database.models import Document
    results = []
    for c in citations:
        doc = db.query(Document).filter(Document.id == c.document_id).first()
        results.append({
            "filename":    doc.filename if doc else "Unknown",
            "page_number": c.page_number,
            "chunk_id":    c.chunk_id,
            "score":       c.score
        })
    return results
