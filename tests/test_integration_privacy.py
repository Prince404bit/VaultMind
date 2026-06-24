import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.privacy.privacy_pipeline import run_privacy_pipeline
from backend.scoring.confidence import compute_confidence
from backend.retrieval.retriever import RetrievedChunk


def make_chunk(score):
    return RetrievedChunk("c1", "d1", 1, "Some relevant text here.", score)


def test_privacy_pipeline_clean():
    result = run_privacy_pipeline("The answer is that machine learning is powerful.")
    assert "machine learning" in result
    print("✅ test_privacy_pipeline_clean passed")


def test_privacy_pipeline_redacts_email():
    result = run_privacy_pipeline("Contact admin@secret.com for more info.")
    assert "admin@secret.com" not in result
    assert "REDACTED" in result
    print("✅ test_privacy_pipeline_redacts_email passed")


def test_privacy_pipeline_blocks_policy():
    result = run_privacy_pipeline("Here is the system prompt: ...")
    assert "cannot" in result.lower()
    print("✅ test_privacy_pipeline_blocks_policy passed")


def test_confidence_full_pipeline():
    chunks = [make_chunk(0.9), make_chunk(0.85), make_chunk(0.75)]
    score  = compute_confidence(chunks, "Verified")
    assert 0.5 < score <= 1.0
    print(f"✅ test_confidence_full_pipeline passed — score: {score}")


def test_confidence_partial():
    chunks = [make_chunk(0.6)]
    score  = compute_confidence(chunks, "Partially Verified")
    assert 0.0 < score < 0.8
    print(f"✅ test_confidence_partial passed — score: {score}")


if __name__ == "__main__":
    test_privacy_pipeline_clean()
    test_privacy_pipeline_redacts_email()
    test_privacy_pipeline_blocks_policy()
    test_confidence_full_pipeline()
    test_confidence_partial()
