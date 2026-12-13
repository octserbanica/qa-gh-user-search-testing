import pytest

from utils.api_client import get_user, get_user_repos

pytestmark = pytest.mark.api

USER_FIELDS = {"login": str, "id": int, "public_repos": int, "followers": int, "html_url": str}


def test_valid_user_api():
    response = get_user("torvalds")

    assert response.status_code == 200
    assert response.json()["login"] == "torvalds"


def test_user_response_has_expected_fields_and_types():
    body = get_user("torvalds").json()

    for field, expected_type in USER_FIELDS.items():
        assert field in body, f"Missing field: {field}"
        assert isinstance(body[field], expected_type), f"{field} should be {expected_type.__name__}"


def test_username_lookup_is_case_insensitive():
    assert get_user("TorValds").json()["id"] == get_user("torvalds").json()["id"]


def test_repos_endpoint_honours_page_size():
    response = get_user_repos("torvalds", per_page=3)

    assert response.status_code == 200
    assert 0 < len(response.json()) <= 3


def test_rate_limit_headers_are_present():
    headers = get_user("torvalds").headers

    for header in ("X-RateLimit-Limit", "X-RateLimit-Remaining", "X-RateLimit-Reset"):
        assert header in headers, f"Missing header: {header}"
