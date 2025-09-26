
from pages.login_page import LoginPage
from utils import test_data, config
from selenium import webdriver


class TestLoginField:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()

    def test_valid_login_field(self):
        # Go to the site
        self.driver.get(config.BASE_URL)

        # Create page objects
        login_page = LoginPage(self.driver)
        login_page.login_and_click_admin_button(test_data.USERNAME, test_data.PASSWORD)
        admin_text = login_page.check_admin_text()

        assert admin_text == "User Management", f"{admin_text} is not User Management"

    def test_invalid_login_field(self):
        self.driver.get(config.BASE_URL)
        login_page = LoginPage(self.driver)
        login_page.enter_username(test_data.INVALID_USERNAME)
        login_page.enter_password(test_data.INVALID_PASSWORD)
        login_page.click_login_button()
        text_displayed = login_page.assert_invalid_text_appears()
        assert text_displayed == True, f'text did not appear: {text_displayed}'


    @classmethod
    def teardown_class(cls):
        cls.driver.quit()
