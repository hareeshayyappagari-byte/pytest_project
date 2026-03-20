import pytest
from calc import divide

def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_divide_valid():
    assert divide(10, 2) == 5


def test_exception_message():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(5, 0)