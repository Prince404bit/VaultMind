import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.embeddings.cache import get_cached, set_cache, clear_cache


def test_cache_miss():
    clear_cache()
    result = get_cached("some unique text xyz")
    assert result is None
    print("✅ test_cache_miss passed")


def test_cache_hit_memory():
    clear_cache()
    set_cache("hello world", [0.1, 0.2, 0.3])
    result = get_cached("hello world")
    assert result == [0.1, 0.2, 0.3]
    print("✅ test_cache_hit_memory passed")


def test_cache_hit_disk():
    clear_cache()
    set_cache("disk test text", [0.9, 0.8, 0.7])
    # clear memory only
    from backend.embeddings import cache
    cache._memory_cache.clear()
    result = get_cached("disk test text")
    assert result == [0.9, 0.8, 0.7]
    print("✅ test_cache_hit_disk passed")


def test_clear_cache():
    set_cache("temp text", [1.0, 2.0])
    clear_cache()
    assert get_cached("temp text") is None
    print("✅ test_clear_cache passed")


if __name__ == "__main__":
    test_cache_miss()
    test_cache_hit_memory()
    test_cache_hit_disk()
    test_clear_cache()
