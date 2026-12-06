from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException


class LoginPage:
    LOGIN_LINK = (By.CSS_SELECTOR, ".navigation-link[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='username']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='password']")
    LOGIN_BTN = (By.CSS_SELECTOR,"button[type = 'submit']")
    OK_BTN = (By.XPATH, "//a[normalize-space()='OK']")
    Log_OUT_BTN = (By.XPATH,"//button[normalize-space()='Log out']")

    def __init__(self, driver):
        self.driver = driver

    def open_login_form(self):
        self.driver.find_element(*self.LOGIN_LINK).click()

    def fill_email(self, email):
        field = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.EMAIL_INPUT)
        )
        field.clear()
        field.send_keys(email)



    def fill_password(self, password):
        field = self.driver.find_element(*self.PASSWORD_INPUT)
        field.clear()
        field.send_keys(password)

    def submit_login(self):
        self.driver.find_element(*self.LOGIN_BTN).click()

    def confirm_login(self):
        WebDriverWait(self.driver, 5).until(
            expected_conditions.element_to_be_clickable(self.OK_BTN)
        ).click()

    def is_log_out(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.Log_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False
