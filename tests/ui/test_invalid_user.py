import pytest

from pages.search_page import SearchPage

pytestmark = pytest.mark.ui


@pytest.mark.xfail(reason="Known defect: unknown user shows no error and the previous profile stays", strict=False)
def test_search_invalid_user_shows_error(driver):
    page = SearchPage(driver).open()

    page.search_user("user_does_not_exist_123123")

    assert page.wait_for_text(r"no user|not found"), "No error message shown for an unknown user"


def test_search_invalid_user_keeps_page_usable(driver):
    page = SearchPage(driver).open()

    page.search_user("user_does_not_exist_123123")
    page.search_user("torvalds")

    assert page.wait_for_profile("Linus Torvalds")
