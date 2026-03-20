import pytest
from users import add_user, get_user, remove_user

@pytest.mark.smoke
def test_app_runs():
    assert True

@pytest.mark.smoke
def test_basic_user():
    add_user("smoke", "123")
    assert get_user("smoke") == "123"
    remove_user("smoke")

@pytest.mark.sanity
def test_login_feature():
    add_user("sanity", "123")
    assert get_user("sanity") == "123"
    remove_user("sanity")