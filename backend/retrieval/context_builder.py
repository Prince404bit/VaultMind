from typing import List
from backend.retrieval.retriever import RetrievedChunk


def build_context(chunks: List[RetrievedChunk]) -> str:
    if not chunks:
        return ""
    parts = []
    for i, chunk in enumerate(chunks):
        parts.append(f"[Source {i+1} | Page {chunk.page_number}]\n{chunk.text}")
    return "\n\n".join(parts)
