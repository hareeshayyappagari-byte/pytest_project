from users import add_user, get_user, remove_user

def test_old_feature_1():
    add_user("r1", "123")
    assert get_user("r1") == "123"
    remove_user("r1")

def test_old_feature_2():
    add_user("r2", "456")
    assert get_user("r2") == "456"
    remove_user("r2")

def test_old_feature_3():
    add_user("r3", "789")
    assert get_user("r3") == "789"
    remove_user("r3")