from users import add_user, get_user, remove_user

def test_sql_like_input():
    username = "' OR 1=1 --"
    add_user(username, "123")
    assert get_user(username) == "123"
    remove_user(username)

def test_special_chars():
    add_user("user@#$", "pwd")
    assert get_user("user@#$") == "pwd"
    remove_user("user@#$")

def test_long_username():
    uname = "u" * 100
    add_user(uname, "123")
    assert get_user(uname) == "123"
    remove_user(uname)