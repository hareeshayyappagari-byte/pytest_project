def test_one(shared_data):
    shared_data["count"] += 1
    assert shared_data["count"] == 1

def test_two(shared_data):
    shared_data["count"] += 1
    assert shared_data["count"] == 2