
from pages.search_page import SearchPage

def test_search_invalid_user(driver):
    page = SearchPage(driver)
    page.open()

    page.search_user("user_does_not_exist_123123")

    assert page.error_displayed()
