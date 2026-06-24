import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.retrieval.context_builder import build_context
from backend.retrieval.prompt_builder import build_prompt
from backend.retrieval.retriever import RetrievedChunk


def make_chunk(text, page):
    return RetrievedChunk(chunk_id="c1", document_id="d1", page_number=page, text=text, score=0.9)


def test_context_contains_text():
    chunks  = [make_chunk("RAM is memory.", 1), make_chunk("CPU processes data.", 2)]
    context = build_context(chunks)
    assert "RAM is memory." in context
    assert "Page 1" in context
    assert "Page 2" in context
    print("✅ test_context_contains_text passed")


def test_prompt_contains_question():
    prompt = build_prompt("What is RAM?", "RAM is memory.")
    assert "What is RAM?" in prompt
    assert "RAM is memory." in prompt
    assert "ONLY" in prompt
    print("✅ test_prompt_contains_question passed")


def test_empty_chunks():
    context = build_context([])
    assert context == ""
    print("✅ test_empty_chunks passed")


if __name__ == "__main__":
    test_context_contains_text()
    test_prompt_contains_question()
    test_empty_chunks()
