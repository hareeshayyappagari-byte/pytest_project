import pytest
from users import add_user

def test_empty_username():
    with pytest.raises(ValueError):
        add_user("", "123")

def test_empty_password():
    with pytest.raises(ValueError):
        add_user("user", "")

def test_none_input():
    with pytest.raises(ValueError):
        add_user(None, "123")