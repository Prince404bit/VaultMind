import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.retrieval.context_builder import build_context
from backend.retrieval.prompt_builder import build_prompt
from backend.retrieval.retriever import RetrievedChunk


def make_chunks():
    return [
        RetrievedChunk("c1", "d1", 1, "Python is a high-level programming language.", 0.95),
        RetrievedChunk("c2", "d1", 2, "Python was created by Guido van Rossum.",      0.88),
        RetrievedChunk("c3", "d1", 3, "Python supports object-oriented programming.", 0.80),
    ]


def test_context_build():
    chunks  = make_chunks()
    context = build_context(chunks)
    assert "Python is a high-level" in context
    assert "Page 1" in context
    assert "Page 2" in context
    assert "Source 1" in context
    print("✅ test_context_build passed")


def test_prompt_build():
    chunks  = make_chunks()
    context = build_context(chunks)
    prompt  = build_prompt("What is Python?", context)
    assert "What is Python?" in prompt
    assert "Python is a high-level" in prompt
    assert "ONLY" in prompt
    assert "CONTEXT START" in prompt
    print("✅ test_prompt_build passed")


def test_full_retrieval_to_prompt_pipeline():
    chunks  = make_chunks()
    context = build_context(chunks)
    prompt  = build_prompt("Who created Python?", context)
    assert "Guido van Rossum" in prompt
    assert len(prompt) > 100
    print("✅ test_full_retrieval_to_prompt_pipeline passed")


def test_no_chunks_prompt():
    context = build_context([])
    prompt  = build_prompt("What is Python?", context)
    assert "What is Python?" in prompt
    print("✅ test_no_chunks_prompt passed")


if __name__ == "__main__":
    test_context_build()
    test_prompt_build()
    test_full_retrieval_to_prompt_pipeline()
    test_no_chunks_prompt()
