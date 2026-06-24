from sentence_transformers import SentenceTransformer
from backend.config import config
from backend.logger import get_logger
from backend.embeddings.cache import get_cached, set_cache

logger = get_logger(__name__)

_model = None

def get_model() -> SentenceTransformer:
    global _model
    if _model is None:
        model_name = config["embeddings"]["model_name"]
        _model = SentenceTransformer(model_name)
        logger.info(f"Embedding model loaded: {model_name}")
    return _model

def embed_text(text: str) -> list:
    cached = get_cached(text)
    if cached is not None:
        return cached
    model  = get_model()
    vector = model.encode(text).tolist()
    set_cache(text, vector)
    return vector

def embed_batch(texts: list) -> list:
    vectors = []
    missing_texts  = []
    missing_index  = []

    for i, text in enumerate(texts):
        cached = get_cached(text)
        if cached is not None:
            vectors.append(cached)
        else:
            vectors.append(None)
            missing_texts.append(text)
            missing_index.append(i)

    if missing_texts:
        model      = get_model()
        new_vectors = model.encode(missing_texts).tolist()
        for idx, vector in zip(missing_index, new_vectors):
            vectors[idx] = vector
            set_cache(texts[idx], vector)

    return vectors
