import os

from pages.login_page import LoginPage

#VALID_EMAIL = os.getenv("ILCARRO_EMAIL")
#VALID_PASSWORD = os.getenv("ILCARRO_PASSWORD")
VALID_EMAIL = "Migel.test@gmail.com"
VALID_PASSWORD = "Test1234$"

def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()
    login_page.confirm_login()

    assert login_page.is_log_out(), "Log out should be visible after login"


