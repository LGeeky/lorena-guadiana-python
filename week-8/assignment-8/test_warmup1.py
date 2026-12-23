# 3 passed in 0.04s
from warmup1 import safe_divide


def test_divide_whole_numbers():
    assert safe_divide(10, 2) == 5


def test_divide_non_whole_result():
    assert safe_divide(10, 4) == 2.5


def test_divide_by_zero_returns_none():
    assert safe_divide(10, 0) is None