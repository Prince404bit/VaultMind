import sys
sys.path.insert(0, ".")

from database.vector_store import get_collection
from database.database import SessionLocal
from database.models import Document, Chunk, Embedding

db = SessionLocal()

# Check SQLite
docs   = db.query(Document).all()
chunks = db.query(Chunk).all()
embeds = db.query(Embedding).all()

print(f"Documents in SQLite: {len(docs)}")
print(f"Chunks in SQLite:    {len(chunks)}")
print(f"Embeddings in SQLite:{len(embeds)}")

if chunks:
    print(f"\nSample chunk text: {chunks[0].text[:100]}")

# Check ChromaDB
col = get_collection()
print(f"\nVectors in ChromaDB: {col.count()}")

# Test retrieval directly
from backend.embeddings.embedder import embed_text
query_vector = embed_text("What is RAM?")
results = col.query(query_embeddings=[query_vector], n_results=3)
print(f"\nDirect ChromaDB query results:")
print(f"IDs: {results['ids']}")
print(f"Distances: {results['distances']}")
if results['documents'][0]:
    print(f"Top result: {results['documents'][0][0][:100]}")

db.close()
