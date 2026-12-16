"""API tests for /users on JSONPlaceholder (public fake API)."""

import pytest

REQUIRED_USER_FIELDS = {"id", "name", "username", "email", "address", "phone", "website", "company"}


@pytest.mark.api
def test_list_users_returns_200_and_10_users(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/users")

    assert response.status_code == 200
    users = response.json()
    assert isinstance(users, list)
    assert len(users) == 10


@pytest.mark.api
def test_list_users_have_required_fields(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/users")

    assert response.status_code == 200
    for user in response.json():
        assert REQUIRED_USER_FIELDS.issubset(user.keys())
        assert "@" in user["email"]
        assert isinstance(user["address"], dict)
        assert "city" in user["address"]
        assert isinstance(user["company"], dict)
        assert "name" in user["company"]


@pytest.mark.api
@pytest.mark.parametrize("user_id, expected_name", [(1, "Leanne Graham"), (2, "Ervin Howell")])
def test_get_single_user_returns_expected_user(api_session, api_base_url, user_id, expected_name):
    response = api_session.get(f"{api_base_url}/users/{user_id}")

    assert response.status_code == 200
    user = response.json()
    assert user["id"] == user_id
    assert user["name"] == expected_name
    assert REQUIRED_USER_FIELDS.issubset(user.keys())


@pytest.mark.api
def test_get_nonexistent_user_returns_404(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/users/999999")

    assert response.status_code == 404
