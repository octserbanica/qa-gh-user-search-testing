
from pages.search_page import SearchPage

def test_empty_search(driver):
    page = SearchPage(driver)
    page.open()

    page.search_user("")

    assert not page.is_profile_displayed()
