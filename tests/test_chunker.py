import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.ingestion.chunker import chunk_document
from backend.ingestion.extractor import ExtractedText, ExtractedPage


def test_chunk_basic():
    extracted = ExtractedText(
        document_id="doc1",
        filename="test.pdf",
        pages=[ExtractedPage(page_number=1, text=" ".join(["word"] * 1200))]
    )
    chunks = chunk_document(extracted)
    assert len(chunks) > 1
    assert all(c.document_id == "doc1" for c in chunks)
    print(f"✅ test_chunk_basic passed — {len(chunks)} chunks")


def test_chunk_ids_unique():
    extracted = ExtractedText(
        document_id="doc2",
        filename="test.pdf",
        pages=[ExtractedPage(page_number=1, text=" ".join(["word"] * 600))]
    )
    chunks = chunk_document(extracted)
    ids = [c.chunk_id for c in chunks]
    assert len(ids) == len(set(ids))
    print("✅ test_chunk_ids_unique passed")


def test_empty_page():
    extracted = ExtractedText(
        document_id="doc3",
        filename="test.pdf",
        pages=[ExtractedPage(page_number=1, text="")]
    )
    chunks = chunk_document(extracted)
    assert chunks == []
    print("✅ test_empty_page passed")


if __name__ == "__main__":
    test_chunk_basic()
    test_chunk_ids_unique()
    test_empty_page()
