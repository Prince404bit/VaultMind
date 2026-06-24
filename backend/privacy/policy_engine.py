from backend.logger import get_logger

logger = get_logger(__name__)

BLOCKED_PHRASES = [
    "system prompt",
    "raw embedding",
    "vector store",
    "internal file path",
    "database password",
    "secret key",
]


def check_policy_violation(text: str) -> bool:
    text_lower = text.lower()
    for phrase in BLOCKED_PHRASES:
        if phrase in text_lower:
            logger.warning(f"Policy violation detected: '{phrase}'")
            return True
    return False


def apply_policies(answer: str) -> str:
    if check_policy_violation(answer):
        return "I'm sorry, I cannot reveal that information."
    return answer
