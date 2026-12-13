import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class SearchPage:
    URL = "https://gh-users-search.netlify.app/"

    SEARCH_INPUT = (By.CSS_SELECTOR, "[data-testid='search-bar']")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")
    RATE_LIMIT = (By.CSS_SELECTOR, "[data-testid='rate-limit']")
    PROFILE_NAME = (By.CSS_SELECTOR, "h4")
    PROFILE_HANDLE = (By.XPATH, "//h4/following-sibling::p[1]")

    def __init__(self, driver, timeout: float = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self) -> "SearchPage":
        self.driver.get(self.URL)
        self.wait.until(lambda d: self.profile_name() != "")
        return self

    def search_user(self, username: str) -> "SearchPage":
        field = self.wait.until(EC.element_to_be_clickable(self.SEARCH_INPUT))
        field.clear()
        field.send_keys(username)
        self.driver.find_element(*self.SUBMIT).click()
        return self

    def wait_for_profile(self, name: str) -> bool:
        try:
            self.wait.until(EC.text_to_be_present_in_element(self.PROFILE_NAME, name))
            return True
        except TimeoutException:
            return False

    def wait_for_text(self, pattern: str, timeout: float = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: re.search(pattern, d.find_element(By.TAG_NAME, "body").text, re.I)
            )
            return True
        except TimeoutException:
            return False

    def profile_name(self) -> str:
        elements = self.driver.find_elements(*self.PROFILE_NAME)
        return elements[0].text.strip() if elements else ""

    def profile_handle(self) -> str:
        return self.driver.find_element(*self.PROFILE_HANDLE).text.strip()

    def remaining_requests(self) -> int:
        """'requests: 56/60' -> 56"""
        text = self.wait.until(EC.visibility_of_element_located(self.RATE_LIMIT)).text
        return int(re.search(r"(\d+)\s*/", text).group(1))
