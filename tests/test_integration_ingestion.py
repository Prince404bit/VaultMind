import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.database import Base
from database.models import Document, Chunk, Embedding
from backend.services.document_service import save_document
from backend.ingestion.pipeline import run_ingestion


def make_test_db():
    engine     = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(engine)
    Session    = sessionmaker(bind=engine)
    return Session()


def test_upload_to_chunks():
    db      = make_test_db()
    content = b"Artificial Intelligence is the simulation of human intelligence by machines.\n" * 20

    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        f.write(content)
        tmp_path = f.name

    filename = os.path.basename(tmp_path)

    try:
        doc    = save_document(content, filename, db)
        assert doc.id is not None
        count  = run_ingestion(doc.id, db)
        assert count > 0
        chunks = db.query(Chunk).filter(Chunk.document_id == doc.id).all()
        assert len(chunks) == count
        assert all(c.text for c in chunks)
        print(f"✅ test_upload_to_chunks passed — {count} chunks created")
    finally:
        os.unlink(tmp_path)
        db.close()


def test_chunk_has_correct_document_id():
    db      = make_test_db()
    content = b"Deep learning is a subset of machine learning.\n" * 15

    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        f.write(content)
        tmp_path = f.name

    filename = os.path.basename(tmp_path)

    try:
        doc    = save_document(content, filename, db)
        run_ingestion(doc.id, db)
        chunks = db.query(Chunk).filter(Chunk.document_id == doc.id).all()
        assert all(c.document_id == doc.id for c in chunks)
        print("✅ test_chunk_has_correct_document_id passed")
    finally:
        os.unlink(tmp_path)
        db.close()


def test_page_count_updated():
    db      = make_test_db()
    content = b"Neural networks are inspired by the human brain.\n" * 10

    with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
        f.write(content)
        tmp_path = f.name

    filename = os.path.basename(tmp_path)

    try:
        doc = save_document(content, filename, db)
        run_ingestion(doc.id, db)
        db.refresh(doc)
        assert doc.pages >= 1
        print(f"✅ test_page_count_updated passed — pages: {doc.pages}")
    finally:
        os.unlink(tmp_path)
        db.close()


if __name__ == "__main__":
    test_upload_to_chunks()
    test_chunk_has_correct_document_id()
    test_page_count_updated()
