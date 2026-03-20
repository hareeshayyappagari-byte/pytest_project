import pytest
from calc import add

@pytest.mark.math
def test_add():
    assert add(2, 3) == 5


@pytest.mark.slow
def test_slow():
    import time
    time.sleep(1)
    assert True


@pytest.mark.math
def test_add_negative():
    assert add(-1, -1) == -2