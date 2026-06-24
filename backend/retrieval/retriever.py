from dataclasses import dataclass
from typing import List

from backend.embeddings.embedder import embed_text
from database.vector_store import search_vectors
from backend.config import config
from backend.logger import get_logger

logger = get_logger(__name__)

TOP_K               = config["retrieval"]["top_k"]
SIMILARITY_THRESHOLD = config["retrieval"]["similarity_threshold"]


@dataclass
class RetrievedChunk:
    chunk_id:    str
    document_id: str
    page_number: int
    text:        str
    score:       float


def retrieve(question: str) -> List[RetrievedChunk]:
    query_vector = embed_text(question)
    results      = search_vectors(query_vector, TOP_K)

    chunks = []
    ids        = results.get("ids",       [[]])[0]
    texts      = results.get("documents", [[]])[0]
    metadatas  = results.get("metadatas", [[]])[0]
    distances  = results.get("distances", [[]])[0]

    for i, chunk_id in enumerate(ids):
        score = 1 - distances[i]
        if score < SIMILARITY_THRESHOLD:
            continue
        chunks.append(RetrievedChunk(
            chunk_id=chunk_id,
            document_id=metadatas[i].get("document_id", ""),
            page_number=metadatas[i].get("page_number", 0),
            text=texts[i],
            score=round(score, 4)
        ))

    logger.info(f"Retrieved {len(chunks)} chunks for query: '{question[:60]}'")
    return chunks
