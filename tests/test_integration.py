from users import add_user, get_user, remove_user

def test_add_and_get():
    add_user("int1", "123")
    assert get_user("int1") == "123"
    remove_user("int1")

def test_add_remove_flow():
    add_user("int2", "123")
    remove_user("int2")
    assert get_user("int2") is None

def test_multiple_users():
    add_user("a", "1")
    add_user("b", "2")
    assert get_user("a") == "1"
    assert get_user("b") == "2"