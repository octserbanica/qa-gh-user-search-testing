import pytest

from pages.search_page import SearchPage
from utils.api_client import get_user

pytestmark = pytest.mark.ui


def test_search_valid_user(driver):
    page = SearchPage(driver).open()

    page.search_user("torvalds")

    assert page.wait_for_profile("Linus Torvalds"), f"Profile not shown, got: {page.profile_name()!r}"


def test_search_consumes_api_quota(driver):
    page = SearchPage(driver).open()
    before = page.remaining_requests()

    page.search_user("torvalds")
    page.wait_for_profile("Linus Torvalds")

    page.wait.until(lambda d: page.remaining_requests() < before)
    assert page.remaining_requests() < before


@pytest.mark.xfail(reason="Known defect: users without a Twitter handle are shown as '@john doe'", strict=False)
def test_missing_twitter_handle_is_not_faked(driver):
    if get_user("torvalds").json().get("twitter_username"):
        pytest.skip("Test user now has a Twitter handle")

    page = SearchPage(driver).open()
    page.search_user("torvalds")
    page.wait_for_profile("Linus Torvalds")

    assert page.profile_handle() != "@john doe"
