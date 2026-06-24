import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.scoring.confidence import compute_confidence
from backend.retrieval.retriever import RetrievedChunk


def make_chunk(score):
    return RetrievedChunk(chunk_id="c1", document_id="d1", page_number=1, text="text", score=score)


def test_verified_high_score():
    chunks = [make_chunk(0.9), make_chunk(0.8)]
    score  = compute_confidence(chunks, "Verified")
    assert score > 0.7
    print(f"✅ test_verified_high_score passed — score: {score}")


def test_unverified_low_score():
    chunks = [make_chunk(0.4)]
    score  = compute_confidence(chunks, "Unverified")
    assert score < 0.5
    print(f"✅ test_unverified_low_score passed — score: {score}")


def test_no_chunks():
    score = compute_confidence([], "Unverified")
    assert score == 0.0
    print("✅ test_no_chunks passed")


def test_score_max_one():
    chunks = [make_chunk(1.0)] * 5
    score  = compute_confidence(chunks, "Verified")
    assert score <= 1.0
    print(f"✅ test_score_max_one passed — score: {score}")


if __name__ == "__main__":
    test_verified_high_score()
    test_unverified_low_score()
    test_no_chunks()
    test_score_max_one()
