import os

import pytest

from pages.login_page import LoginPage


@pytest.fixture
def login_credentials():
    email = os.getenv("ILCARRO_EMAIL")
    password = os.getenv("ILCARRO_PASSWORD")

    # email = os.getenv("Migel.test@gmail.com")
    # password = os.getenv("Test1234$")
    if not email or not password:
        pytest.skip("Set ILCARRO_EMAIL and ILCARRO_PASSWORD for an existing IlCarro account")
    return email, password


def test_login_success(login_credentials, driver):
    email, password = login_credentials
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(email)
    login_page.fill_password(password)
    login_page.submit_login()

    assert login_page.is_sign_out_visible(), "Log out should be visible after login"
