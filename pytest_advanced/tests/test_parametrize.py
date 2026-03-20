import pytest
from calc import add

@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (5, 5, 10),
    (10, -2, 8),
])
def test_add_multiple(a, b, expected):
    assert add(a, b) == expected


@pytest.mark.parametrize("num", [2, 4, 6, 8])
def test_even_numbers(num):
    assert num % 2 == 0


@pytest.mark.parametrize("num", [1, 3, 5])
def test_odd_numbers(num):
    assert num % 2 != 0