import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pydantic import ValidationError
from backend.api.validators import QueryRequest


def test_valid_question():
    q = QueryRequest(question="What is RAM?")
    assert q.question == "What is RAM?"
    print("✅ test_valid_question passed")


def test_empty_question():
    try:
        QueryRequest(question="  ")
        assert False, "Should have raised"
    except ValidationError:
        print("✅ test_empty_question passed")


def test_short_question():
    try:
        QueryRequest(question="Hi")
        assert False, "Should have raised"
    except ValidationError:
        print("✅ test_short_question passed")


def test_too_long_question():
    try:
        QueryRequest(question="a" * 2001)
        assert False, "Should have raised"
    except ValidationError:
        print("✅ test_too_long_question passed")


if __name__ == "__main__":
    test_valid_question()
    test_empty_question()
    test_short_question()
    test_too_long_question()
