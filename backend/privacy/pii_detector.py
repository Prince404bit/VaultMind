import re
from dataclasses import dataclass
from typing import List

@dataclass
class PIIMatch:
    pii_type: str
    value:    str


PATTERNS = {
    "EMAIL":       r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "PHONE":       r"\b[6-9]\d{9}\b",
    "AADHAAR":     r"\b\d{4}\s\d{4}\s\d{4}\b",
    "PAN":         r"\b[A-Z]{5}[0-9]{4}[A-Z]\b",
    "CREDIT_CARD": r"\b(?:\d[ -]?){13,16}\b",
    "API_KEY":     r"(?i)(api_key|apikey|secret|token)[\"']?\s*[:=]\s*[\"']?[A-Za-z0-9_\-]{16,}",
    "PASSWORD":    r"(?i)(password|passwd|pwd)\s*[:=]\s*\S+",
    "IP_ADDRESS":  r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
}


def scan_pii(text: str) -> List[PIIMatch]:
    matches = []
    for pii_type, pattern in PATTERNS.items():
        for match in re.finditer(pattern, text):
            matches.append(PIIMatch(pii_type=pii_type, value=match.group()))
    return matches


def has_pii(text: str) -> bool:
    return len(scan_pii(text)) > 0
