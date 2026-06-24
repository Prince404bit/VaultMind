import ollama
from backend.logger import get_logger

logger = get_logger(__name__)


def list_models() -> list:
    try:
        result = ollama.list()
        return [m["name"] for m in result.get("models", [])]
    except Exception as e:
        logger.error(f"Could not list models: {e}")
        return []


def model_exists(model_name: str) -> bool:
    return model_name in list_models()


def pull_model(model_name: str):
    logger.info(f"Pulling model: {model_name}")
    ollama.pull(model_name)
    logger.info(f"Model ready: {model_name}")
