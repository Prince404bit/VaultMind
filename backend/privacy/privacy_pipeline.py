from backend.privacy.pii_detector import scan_pii
from backend.privacy.response_filter import filter_response
from backend.privacy.policy_engine import apply_policies
from backend.config import config
from backend.logger import get_logger

logger = get_logger(__name__)


def run_privacy_pipeline(answer: str) -> str:
    if not config["privacy"]["enable_pii_detection"]:
        return answer

    # Step 1: Check hard policy rules
    answer = apply_policies(answer)

    # Step 2: Redact any PII found
    answer = filter_response(answer)

    return answer
