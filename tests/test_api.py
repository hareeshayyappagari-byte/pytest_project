def fake_api_create_user():
    return {"status": 201}

def fake_api_get_users():
    return {"status": 200}

def test_create_api():
    res = fake_api_create_user()
    assert res["status"] == 201

def test_get_api():
    res = fake_api_get_users()
    assert res["status"] == 200

def test_api_health():
    assert fake_api_get_users()["status"] == 200