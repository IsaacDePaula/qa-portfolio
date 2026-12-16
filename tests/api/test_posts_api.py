"""API tests for /posts on JSONPlaceholder (public fake API).

JSONPlaceholder is a fake API for prototyping: writes are not persisted,
but the API echoes the payload and returns the documented status codes.
"""

import pytest

REQUIRED_POST_FIELDS = {"userId", "id", "title", "body"}


@pytest.mark.api
def test_list_posts_returns_200_and_100_posts(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/posts")

    assert response.status_code == 200
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == 100


@pytest.mark.api
def test_list_posts_have_required_fields(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/posts")

    assert response.status_code == 200
    for post in response.json():
        assert REQUIRED_POST_FIELDS.issubset(post.keys())
        assert isinstance(post["id"], int)
        assert isinstance(post["userId"], int)
        assert isinstance(post["title"], str) and post["title"]
        assert isinstance(post["body"], str) and post["body"]


@pytest.mark.api
@pytest.mark.parametrize("post_id", [1, 2, 50])
def test_get_single_post_returns_expected_fields(api_session, api_base_url, post_id):
    response = api_session.get(f"{api_base_url}/posts/{post_id}")

    assert response.status_code == 200
    post = response.json()
    assert post["id"] == post_id
    assert REQUIRED_POST_FIELDS.issubset(post.keys())


@pytest.mark.api
def test_create_post_returns_201_and_echoes_payload(api_session, api_base_url):
    payload = {"title": "QA portfolio", "body": "Testing post creation", "userId": 1}

    response = api_session.post(f"{api_base_url}/posts", json=payload)

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == payload["title"]
    assert created["body"] == payload["body"]
    assert created["userId"] == payload["userId"]
    assert "id" in created


@pytest.mark.api
def test_update_post_returns_200_and_updated_title(api_session, api_base_url):
    payload = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}

    response = api_session.put(f"{api_base_url}/posts/1", json=payload)

    assert response.status_code == 200
    assert response.json()["title"] == "Updated title"


@pytest.mark.api
def test_delete_post_returns_200(api_session, api_base_url):
    response = api_session.delete(f"{api_base_url}/posts/1")

    assert response.status_code == 200


@pytest.mark.api
def test_get_nonexistent_post_returns_404(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/posts/999999")

    assert response.status_code == 404


@pytest.mark.api
def test_get_post_with_non_numeric_id_returns_404(api_session, api_base_url):
    response = api_session.get(f"{api_base_url}/posts/not-a-number")

    # JSONPlaceholder returns 404 for a non-numeric post id.
    assert response.status_code == 404
