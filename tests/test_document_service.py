import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.services.document_service import is_allowed_file, is_allowed_size


def test_allowed_extensions():
    assert is_allowed_file("notes.pdf")  == True
    assert is_allowed_file("data.txt")   == True
    assert is_allowed_file("report.docx")== True
    assert is_allowed_file("virus.exe")  == False
    assert is_allowed_file("image.png")  == False
    print("✅ test_allowed_extensions passed")


def test_allowed_size(tmp_path):
    small_file = tmp_path / "small.txt"
    small_file.write_bytes(b"a" * 1024)
    assert is_allowed_size(str(small_file)) == True
    print("✅ test_allowed_size passed")


if __name__ == "__main__":
    test_allowed_extensions()
    import tempfile, pathlib
    with tempfile.TemporaryDirectory() as tmp:
        test_allowed_size(pathlib.Path(tmp))
