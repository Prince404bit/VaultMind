import ollama
from backend.config import config
from backend.logger import get_logger

logger = get_logger(__name__)

MODEL_NAME  = config["llm"]["model_name"]
MAX_TOKENS  = config["llm"]["max_tokens"]
TEMPERATURE = config["llm"]["temperature"]


def generate_answer(prompt: str) -> str:
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            options={
                "num_predict": MAX_TOKENS,
                "temperature": TEMPERATURE
            }
        )
        answer = response["message"]["content"].strip()
        logger.info(f"LLM response generated ({len(answer)} chars)")
        return answer

    except Exception as e:
        logger.error(f"LLM error: {e}")
        raise RuntimeError(f"LLM failed: {e}")


def stream_answer(prompt: str):
    try:
        stream = ollama.chat(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            stream=True,
            options={
                "num_predict": MAX_TOKENS,
                "temperature": TEMPERATURE
            }
        )
        for chunk in stream:
            yield chunk["message"]["content"]

    except Exception as e:
        logger.error(f"LLM stream error: {e}")
        raise RuntimeError(f"LLM stream failed: {e}")
