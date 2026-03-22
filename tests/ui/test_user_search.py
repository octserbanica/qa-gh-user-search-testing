
from pages.search_page import SearchPage

def test_search_valid_user(driver):
    page = SearchPage(driver)
    page.open()

    page.search_user("torvalds")

    assert page.is_profile_displayed()
