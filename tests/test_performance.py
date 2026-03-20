from users import add_user, users

def test_bulk_users():
    for i in range(100):
        add_user(f"user{i}", "123")

    assert len(users) >= 100