from typing import List
from backend.retrieval.retriever import RetrievedChunk


VERIFICATION_WEIGHTS = {
    "Verified":           1.0,
    "Partially Verified": 0.6,
    "Unverified":         0.1
}


def compute_confidence(chunks: List[RetrievedChunk], verification_label: str) -> float:
    if not chunks:
        return 0.0

    retrieval_quality  = sum(c.score for c in chunks) / len(chunks)
    source_coverage    = min(len(chunks) / 5, 1.0)
    verification_score = VERIFICATION_WEIGHTS.get(verification_label, 0.1)

    confidence = (retrieval_quality * 0.5) + (verification_score * 0.3) + (source_coverage * 0.2)
    return round(min(confidence, 1.0), 4)
