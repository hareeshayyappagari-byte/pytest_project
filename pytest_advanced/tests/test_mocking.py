from unittest.mock import Mock

def test_mock_simple():
    mock = Mock()
    mock.return_value = 10

    assert mock() == 10


def test_mock_method():
    api = Mock()
    api.get_user.return_value = {"name": "harish"}

    assert api.get_user()["name"] == "harish"


def test_mock_call():
    mock = Mock()
    mock(1, 2)

    mock.assert_called_with(1, 2)