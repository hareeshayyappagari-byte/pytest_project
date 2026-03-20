from users import add_user, get_user, remove_user

def test_add_user():
    add_user("u1", "123")
    assert get_user("u1") == "123"
    remove_user("u1")

def test_get_user_none():
    assert get_user("unknown") is None

def test_remove_user():
    add_user("u2", "123")
    remove_user("u2")
    assert get_user("u2") is None