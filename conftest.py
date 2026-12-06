import pytest
from selenium import webdriver

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    try:
        browser.maximize_window()
        browser.get("https://icarro-v1.netlify.app/search?page=0&size=10")
        yield browser
    finally:
        browser.quit()

