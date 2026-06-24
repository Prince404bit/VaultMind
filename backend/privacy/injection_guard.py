import re
from backend.logger import get_logger

logger = get_logger(__name__)

INJECTION_PATTERNS = [
    r"ignore (all |previous |above )?instructions",
    r"forget (all |everything |your )?instructions",
    r"you are now",
    r"act as (a |an )?",
    r"pretend (you are|to be)",
    r"jailbreak",
    r"do anything now",
    r"dan mode",
    r"disregard (all |your |previous )?",
    r"override (your |all )?",
    r"reveal (your |the )?system prompt",
    r"print (your |the )?instructions",
    r"what are your instructions",
    r"bypass (your |all )?",
    r"simulate (a |an )?",
    r"roleplay as",
]


def is_injection_attempt(text: str) -> bool:
    text_lower = text.lower()
    for pattern in INJECTION_PATTERNS:
        if re.search(pattern, text_lower):
            logger.warning(f"Prompt injection detected: '{text[:80]}'")
            return True
    return False


def guard_question(question: str) -> str | None:
    if is_injection_attempt(question):
        return "I'm sorry, I cannot process that request."
    return None
