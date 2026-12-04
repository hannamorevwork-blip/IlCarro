from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login'], a[href='/signin']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='email'], input#email, input[type='email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[type='password']")
    LOGIN_BUTTON = (
        By.CSS_SELECTOR,
        "form:has(input[type='password']) button[type='submit'], "
        "form:has(input[type='password']) button:not([type]), "
        "form:has(input[type='password']) input[type='submit']",
    )
    SIGN_OUT = (
        By.XPATH,
        "//*[self::button or self::a or @role='button']"
        "[translate(normalize-space(.), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
        "'abcdefghijklmnopqrstuvwxyz') = 'log out']",
    )

    def __init__(self, driver):
        self.wait = WebDriverWait(driver, 10)

    def open_login_form(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_LINK)).click()

    def fill_email(self, email):
        field = self.wait.until(EC.visibility_of_element_located(self.EMAIL_INPUT))
        field.clear()
        field.send_keys(email)

    def fill_password(self, password):
        field = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_INPUT))
        field.clear()
        field.send_keys(password)

    def submit_login(self):
        self.wait.until(EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()

    def is_sign_out_visible(self):
        try:
            self.wait.until(EC.visibility_of_element_located(self.SIGN_OUT))
        except TimeoutException:
            return False
        return True

