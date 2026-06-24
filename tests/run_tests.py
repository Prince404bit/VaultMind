import subprocess, sys

tests = [
    "tests/test_chunker.py",
    "tests/test_privacy.py",
    "tests/test_confidence.py",
    "tests/test_document_service.py",
    "tests/test_prompt.py",
    "tests/test_validators.py",
    "tests/test_cache.py",
    "tests/test_security.py",
    "tests/test_integration_ingestion.py",
    "tests/test_integration_retrieval.py",
    "tests/test_integration_privacy.py",
    "tests/test_security_advanced.py",
]

print("=" * 40)
print("Running PrivacyGPT Test Suite")
print("=" * 40)

failed = 0
for test in tests:
    print(f"\n▶ {test}")
    result = subprocess.run([sys.executable, test])
    if result.returncode != 0:
        failed += 1

print("\n" + "=" * 40)
if failed == 0:
    print("✅ All tests passed.")
else:
    print(f"❌ {failed} test(s) failed.")
print("=" * 40)
