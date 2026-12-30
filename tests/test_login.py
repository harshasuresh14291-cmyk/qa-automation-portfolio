import pytest
from login import login


@pytest.mark.parametrize(
    "username, password, expected",
    [
        ("qa_user", "Test@123", "Login successful"),
        ("wrong_user", "Test@123", "Invalid username or password"),
        ("qa_user", "wrong", "Invalid username or password"),
        ("", "Test@123", "Username and password are required"),
        ("qa_user", "", "Username and password are required"),
        ("", "", "Username and password are required"),
    ]
)
def test_login(username, password, expected):
    assert login(username, password) == expected
