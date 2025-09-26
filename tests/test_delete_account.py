import time
from pages.base_page import CreateAccountPage
from pages.login_page import LoginPage
from utils import test_data, config
from selenium import webdriver
import pytest

class TestDeletingAccount:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.maximize_window()

    def teardown_method(self):
        # Clear cookies and reset to clean state because web app does not close after a test
        self.__class__.driver.delete_all_cookies()

    def setup_method(self):

        self.__class__.driver.get(config.BASE_URL)
        self.create_account = CreateAccountPage(self.__class__.driver)
        self.login_page = LoginPage(self.__class__.driver)
        # Login once for each test
        self.login_page.login_and_click_admin_button(test_data.USERNAME, test_data.PASSWORD)

    @pytest.mark.positive
    def test_delete_account(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.DELETED_USERNAME_INPUT,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        self.driver.implicitly_wait(3)
        self.create_account.search_for_the_username(test_data.DELETED_USERNAME_INPUT)
        time.sleep(2)
        self.create_account.click_delete_button()
        self.create_account.click_confirm_delete_button()
        count = self.create_account.get_container_count()
        assert count == 0, f"System did not delete admin, still found {count} container(s)"

    @pytest.mark.positive
    def test_delete_multiple_accounts(self):
        time.sleep(3)
        self.create_account.click_checkboxes(start=2, count=3)
        container_count = self.create_account.get_container_count()
        print(container_count)
        time.sleep(3)
        self.create_account.click_the_delete_selected_button()
        self.create_account.click_confirm_delete_button()
        time.sleep(3)
        count_after_deleting = self.create_account.get_container_count()
        print(count_after_deleting)
        expected_count = container_count - 3
        assert count_after_deleting == expected_count, f"Expected {expected_count} but got {count_after_deleting}"

    @pytest.mark.positive
    def test_cancel_deleting_account(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.DELETED_USERNAME_INPUT,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        self.driver.implicitly_wait(3)
        self.create_account.search_for_the_username(test_data.DELETED_USERNAME_INPUT_2)
        self.create_account.click_delete_button()
        self.create_account.click_the_cancel_button()
        username_not_deleted = self.create_account.assert_username_visible_by_xpath(
            test_data.DELETED_USERNAME_INPUT
        )
        assert username_not_deleted == True, f'{test_data.DELETED_USERNAME_INPUT_2} should be visible'

    @classmethod
    def teardown_class(cls):
        if hasattr(cls, 'driver'):
            cls.driver.quit()