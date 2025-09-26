from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class LoginPage:
    # log in locators
    USERNAME_FIELD = (By.NAME, "username")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_FIELD = (By.XPATH, "//button[normalize-space()='Login']")
    CHECK_ADMIN_TEXT = (By.XPATH, "//h6[text()='User Management']")
    ADMIN_BUTTON = (By.LINK_TEXT, "Admin")
    INVALID_USERNAME_TEXT = (By.XPATH, "//p[text()='Invalid credentials']")

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def enter_username(self, username):
        elem = self.wait.until(EC.visibility_of_element_located(self.USERNAME_FIELD))
        elem.send_keys(username)

    def enter_password(self, password):
        elem = self.wait.until(EC.visibility_of_element_located(self.PASSWORD_FIELD))
        elem.send_keys(password)

    def click_login_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.LOGIN_FIELD))
        btn.click()

    def click_admin_button(self):
        btn = self.wait.until(EC.element_to_be_clickable(self.ADMIN_BUTTON))
        btn.click()

    def check_admin_text(self):
        elem = self.wait.until(EC.visibility_of_element_located(self.CHECK_ADMIN_TEXT))
        return elem.text

    def login_and_click_admin_button(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login_button()
        self.click_admin_button()

    def assert_invalid_text_appears(self):
        txt = self.wait.until(EC.presence_of_element_located(self.INVALID_USERNAME_TEXT))
        assert txt.is_displayed()
        return True


