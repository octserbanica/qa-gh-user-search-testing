import pytest

from utils.api_client import get_user

pytestmark = pytest.mark.api


def test_invalid_user_api():
    response = get_user("user_that_should_not_exist_123123")

    assert response.status_code == 404
    assert response.json()["message"] == "Not Found"


@pytest.mark.parametrize("username", ["a" * 40, "bad user", "-leading-dash"], ids=["too-long", "space", "leading-dash"])
def test_invalid_username_formats_return_404(username):
    assert get_user(username).status_code == 404
