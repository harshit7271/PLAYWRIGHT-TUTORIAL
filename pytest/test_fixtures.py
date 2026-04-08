import pytest
from fixtures import UserManager


@pytest.fixtures
def user_manager():
    """Fixture to create a fresh UserManager instance before each test."""
    return UserManager()


def test_add_user(user_manager):
    assert user_manager.add_user(
        "harshit_singh", "harshit@example.com") == True
    assert user_manager.get_user_email(
        "harshit_singh") == "harshit@example.com"


def test_add_existing_user(user_manager):
    user_manager.add_user("harshit_singh", "harshit@example.com")
    with pytest.raises(ValueError, match="User already exists"):
        user_manager.add_user("harshit_singh", "harshit@example.com")
