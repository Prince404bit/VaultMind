import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.privacy.pii_detector import scan_pii, has_pii
from backend.privacy.response_filter import redact_text


def test_email_detection():
    matches = scan_pii("Contact me at test@example.com")
    assert any(m.pii_type == "EMAIL" for m in matches)
    print("✅ test_email_detection passed")


def test_phone_detection():
    matches = scan_pii("Call me at 9876543210")
    assert any(m.pii_type == "PHONE" for m in matches)
    print("✅ test_phone_detection passed")


def test_pan_detection():
    matches = scan_pii("My PAN is ABCDE1234F")
    assert any(m.pii_type == "PAN" for m in matches)
    print("✅ test_pan_detection passed")


def test_no_pii():
    assert not has_pii("The sky is blue and the sun is bright.")
    print("✅ test_no_pii passed")


def test_redaction():
    result = redact_text("Email: hello@test.com Phone: 9876543210")
    assert "hello@test.com" not in result
    assert "9876543210" not in result
    print("✅ test_redaction passed")


if __name__ == "__main__":
    test_email_detection()
    test_phone_detection()
    test_pan_detection()
    test_no_pii()
    test_redaction()
