
from selenium.webdriver.common.by import By

class SearchPage:

    URL = "https://gh-users-search.netlify.app/"

    SEARCH_INPUT = (By.CSS_SELECTOR, "input")
    USER_CARD = (By.CSS_SELECTOR, ".user")
    ERROR = (By.CSS_SELECTOR, ".error")

    def __init__(self, driver):
        self.driver = driver

    def open(self):
        self.driver.get(self.URL)

    def search_user(self, username):
        search = self.driver.find_element(*self.SEARCH_INPUT)
        search.clear()
        search.send_keys(username)
        search.submit()

    def is_profile_displayed(self):
        return len(self.driver.find_elements(*self.USER_CARD)) > 0

    def error_displayed(self):
        return len(self.driver.find_elements(*self.ERROR)) > 0
