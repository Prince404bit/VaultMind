import chromadb
from backend.config import config
from backend.logger import get_logger

logger = get_logger(__name__)

_client     = None
_collection = None

def get_collection():
    global _client, _collection
    if _collection is None:
        db_path = config["database"]["vector_db_path"]
        _client = chromadb.PersistentClient(path=db_path)
        _collection = _client.get_or_create_collection(name="privacygpt_chunks")
        logger.info("ChromaDB collection ready")
    return _collection

def insert_vectors(chunk_ids: list, vectors: list, texts: list, metadatas: list):
    col = get_collection()
    col.upsert(ids=chunk_ids, embeddings=vectors, documents=texts, metadatas=metadatas)
    logger.info(f"Inserted {len(chunk_ids)} vectors into ChromaDB")

def search_vectors(query_vector: list, top_k: int) -> dict:
    col = get_collection()
    return col.query(query_embeddings=[query_vector], n_results=top_k)

def delete_vectors(chunk_ids: list):
    col = get_collection()
    col.delete(ids=chunk_ids)
    logger.info(f"Deleted {len(chunk_ids)} vectors from ChromaDB")
