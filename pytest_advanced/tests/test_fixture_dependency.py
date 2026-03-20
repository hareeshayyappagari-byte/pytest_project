import pytest

@pytest.fixture
def base():
    return 10

@pytest.fixture
def double(base):
    return base * 2

def test_dependency(double):
    assert double == 20