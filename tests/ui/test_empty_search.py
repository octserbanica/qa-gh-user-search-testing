import pytest

from pages.search_page import SearchPage

pytestmark = pytest.mark.ui


def test_empty_search_keeps_current_profile(driver):
    page = SearchPage(driver).open()
    shown_before = page.profile_name()
    quota_before = page.remaining_requests()

    page.search_user("")

    assert page.profile_name() == shown_before
    assert page.remaining_requests() == quota_before, "Empty search should not call the API"
