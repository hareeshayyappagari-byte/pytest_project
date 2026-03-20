from users import login, change_password

def test_login_success(user_data):
    u, p = user_data
    assert login(u, p)

def test_login_fail(user_data):
    u, _ = user_data
    assert not login(u, "wrong")

def test_change_password(user_data):
    u, p = user_data
    assert change_password(u, p, "new123")