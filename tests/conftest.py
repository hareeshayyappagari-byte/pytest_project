import pytest
from users import add_user, remove_user

@pytest.fixture
def user_data():
    username, pwd = "harish", "123"
    remove_user(username)
    add_user(username, pwd)
    yield username, pwd
    remove_user(username)