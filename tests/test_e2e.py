from users import add_user, login, remove_user

def test_full_flow():
    add_user("e2e", "123")
    assert login("e2e", "123")
    remove_user("e2e")
    assert not login("e2e", "123")

def test_signup_login():
    add_user("flow", "111")
    assert login("flow", "111")
    remove_user("flow")

def test_full_cycle():
    add_user("cycle", "222")
    assert login("cycle", "222")
    remove_user("cycle")