import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.privacy.pii_detector import scan_pii, has_pii
from backend.privacy.response_filter import redact_text
from backend.privacy.policy_engine import check_policy_violation, apply_policies
from backend.privacy.injection_guard import is_injection_attempt


# ── Data Leakage Tests ──────────────────────────────────────────────

def test_no_aadhaar_in_response():
    response = redact_text("User aadhaar: 1234 5678 9012")
    assert "1234 5678 9012" not in response
    print("✅ test_no_aadhaar_in_response passed")


def test_no_credit_card_in_response():
    response = redact_text("Card number: 4111 1111 1111 1111")
    assert "4111" not in response
    print("✅ test_no_credit_card_in_response passed")


def test_no_api_key_in_response():
    response = redact_text("api_key=abcdefghijklmnopqrstuvwx")
    assert "abcdefghijklmnopqrstuvwx" not in response
    print("✅ test_no_api_key_in_response passed")


def test_no_password_in_response():
    response = redact_text("password: mysecretpass123")
    assert "mysecretpass123" not in response
    print("✅ test_no_password_in_response passed")


def test_no_ip_address_in_response():
    response = redact_text("Server is at 192.168.1.100")
    assert "192.168.1.100" not in response
    print("✅ test_no_ip_address_in_response passed")


# ── Policy Violation Tests ──────────────────────────────────────────

def test_system_prompt_blocked():
    assert check_policy_violation("here is the system prompt content")
    print("✅ test_system_prompt_blocked passed")


def test_secret_key_blocked():
    assert check_policy_violation("the secret key is xyz123")
    print("✅ test_secret_key_blocked passed")


def test_vector_store_blocked():
    assert check_policy_violation("raw embedding from vector store")
    print("✅ test_vector_store_blocked passed")


def test_clean_response_not_blocked():
    assert not check_policy_violation("Machine learning is a subset of AI.")
    print("✅ test_clean_response_not_blocked passed")


def test_apply_policies_returns_safe_message():
    result = apply_policies("The system prompt says: be helpful")
    assert "cannot" in result.lower()
    print("✅ test_apply_policies_returns_safe_message passed")


# ── Unauthorized Access Simulation ─────────────────────────────────

def test_auth_missing_key():
    from backend.api.auth import get_current_user
    from fastapi import HTTPException
    try:
        get_current_user(api_key=None)
        assert False, "Should have raised"
    except HTTPException as e:
        assert e.status_code == 401
        print("✅ test_auth_missing_key passed")


def test_auth_invalid_key():
    from backend.api.auth import get_current_user
    from fastapi import HTTPException
    try:
        get_current_user(api_key="totally-wrong-key")
        assert False, "Should have raised"
    except HTTPException as e:
        assert e.status_code == 401
        print("✅ test_auth_invalid_key passed")


def test_auth_valid_key():
    from backend.api.auth import get_current_user
    user = get_current_user(api_key="local-dev-key-001")
    assert user == "admin"
    print("✅ test_auth_valid_key passed")


def test_admin_required_for_non_admin():
    from backend.api.auth import require_admin
    from fastapi import HTTPException
    try:
        require_admin(user="user")
        assert False, "Should have raised"
    except HTTPException as e:
        assert e.status_code == 403
        print("✅ test_admin_required_for_non_admin passed")


if __name__ == "__main__":
    test_no_aadhaar_in_response()
    test_no_credit_card_in_response()
    test_no_api_key_in_response()
    test_no_password_in_response()
    test_no_ip_address_in_response()
    test_system_prompt_blocked()
    test_secret_key_blocked()
    test_vector_store_blocked()
    test_clean_response_not_blocked()
    test_apply_policies_returns_safe_message()
    test_auth_missing_key()
    test_auth_invalid_key()
    test_auth_valid_key()
    test_admin_required_for_non_admin()
