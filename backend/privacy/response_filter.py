import re
from backend.privacy.pii_detector import PATTERNS
from backend.logger import get_logger

logger = get_logger(__name__)

REDACT_MAP = {
    "EMAIL":       "[REDACTED-EMAIL]",
    "PHONE":       "[REDACTED-PHONE]",
    "AADHAAR":     "[REDACTED-AADHAAR]",
    "PAN":         "[REDACTED-PAN]",
    "CREDIT_CARD": "[REDACTED-CARD]",
    "API_KEY":     "[REDACTED-API-KEY]",
    "PASSWORD":    "[REDACTED-PASSWORD]",
    "IP_ADDRESS":  "[REDACTED-IP]",
}


def redact_text(text: str) -> str:
    for pii_type, pattern in PATTERNS.items():
        replacement = REDACT_MAP.get(pii_type, "[REDACTED]")
        text = re.sub(pattern, replacement, text)
    return text


def filter_response(answer: str) -> str:
    redacted = redact_text(answer)
    if redacted != answer:
        logger.warning("PII detected and redacted from response")
    return redacted
