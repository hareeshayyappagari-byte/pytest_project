import pytest

@pytest.fixture(scope="function")
def sample_data():
    return [1, 2, 3]

@pytest.fixture(scope="module")
def shared_data():
    print("\nsetup module")
    yield {"count": 0}
    print("\nteardown module")