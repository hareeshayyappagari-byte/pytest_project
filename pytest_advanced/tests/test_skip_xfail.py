import pytest

@pytest.mark.skip(reason="Not implemented yet")
def test_skip_example():
    assert False


@pytest.mark.xfail(reason="Known bug")
def test_expected_fail():
    assert 1 == 2


def test_runtime_skip():
    pytest.skip("Skipping dynamically")