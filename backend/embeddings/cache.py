import os
import json
import hashlib
from backend.logger import get_logger

logger = get_logger(__name__)

CACHE_DIR = "models/embeddings/cache"
os.makedirs(CACHE_DIR, exist_ok=True)

_memory_cache: dict = {}


def _hash(text: str) -> str:
    return hashlib.md5(text.encode()).hexdigest()


def get_cached(text: str) -> list | None:
    key = _hash(text)

    if key in _memory_cache:
        return _memory_cache[key]

    path = os.path.join(CACHE_DIR, f"{key}.json")
    if os.path.exists(path):
        with open(path, "r") as f:
            vector = json.load(f)
        _memory_cache[key] = vector
        return vector

    return None


def set_cache(text: str, vector: list):
    key  = _hash(text)
    path = os.path.join(CACHE_DIR, f"{key}.json")

    _memory_cache[key] = vector
    with open(path, "w") as f:
        json.dump(vector, f)


def clear_cache():
    _memory_cache.clear()
    for f in os.listdir(CACHE_DIR):
        os.remove(os.path.join(CACHE_DIR, f))
    logger.info("Embedding cache cleared")
