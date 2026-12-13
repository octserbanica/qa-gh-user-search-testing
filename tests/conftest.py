import os

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    """Chrome via Selenium Manager (no driver downloads to manage).
    Headless by default so it runs in CI; set HEADED=1 to watch the browser locally."""
    options = webdriver.ChromeOptions()
    if not os.getenv("HEADED"):
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1400,1000")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()
