
from pages.base_page import CreateAccountPage
from pages.login_page import LoginPage
from utils import test_data, config
from selenium import webdriver
import time
import pytest

class TestCreatingAccount:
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

    """ Positive Test Cases / Boundary Values and Equivalence Partitions"""

    @pytest.mark.positive
    def test_create_valid_account_8_chars(self):
        self.create_account.fill_out_form(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS
        )
        assert username_visible == True, f'{test_data.CREATE_ACCOUNT_USERNAME_8_CHARS} should be visible'

    @pytest.mark.positive
    def test_create_valid_account_5_chars(self):
        self.create_account.fill_out_form(
            test_data.CREATE_ACCOUNT_USERNAME_5_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.CREATE_ACCOUNT_USERNAME_5_CHARS
        )
        assert username_visible == True, f'{test_data.CREATE_ACCOUNT_USERNAME_5_CHARS} should be visible'

    @pytest.mark.positive
    def test_create_valid_account_6_chars(self):
        self.create_account.fill_out_form(
            test_data.CREATE_ACCOUNT_USERNAME_6_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.CREATE_ACCOUNT_USERNAME_6_CHARS
        )
        assert username_visible == True, f'{test_data.CREATE_ACCOUNT_USERNAME_6_CHARS} should be visible'

    @pytest.mark.positive
    def test_create_valid_account_39_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATE_ACCOUNT_USERNAME_39_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(3)
        self.create_account.search_for_the_username(test_data.CREATE_ACCOUNT_USERNAME_39_CHARS)

        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.CREATE_ACCOUNT_USERNAME_39_CHARS
        )
        assert username_visible == True, f'{test_data.CREATE_ACCOUNT_USERNAME_39_CHARS} should be visible'

    @pytest.mark.positive
    def test_create_valid_account_40_chars(self):
        # Fixed: Using correct username variable
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATE_ACCOUNT_USERNAME_40_CHARS,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(3)
        self.create_account.search_for_the_username(test_data.CREATE_ACCOUNT_USERNAME_40_CHARS)

        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.CREATE_ACCOUNT_USERNAME_40_CHARS
        )
        assert username_visible == True, f'{test_data.CREATE_ACCOUNT_USERNAME_40_CHARS} should be visible'

    """ Negative Test Cases / Boundary Values and Equivalence Partitions """
    @pytest.mark.negative
    def test_invalid_username_2_chars(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_2_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        error_displayed = self.create_account.error_message_should_be_5_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_4_chars(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_4_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        error_displayed = self.create_account.error_message_should_be_5_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_empty_field(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_EMPTY_FIELD,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        error_displayed = self.create_account.error_message_should_be_5_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_41_chars(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_41_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        error_displayed = self.create_account.error_message_should_be_less_than_40_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_50_chars(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_50_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        error_displayed = self.create_account.error_message_should_be_less_than_40_characters()
        assert error_displayed == True, f'error message is not displayed'

    """ PASSWORD STRENGTH / UI Validation """

    @pytest.mark.negative
    def test_weak_password_input(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_WEAK,
            test_data.CREATE_ACCOUNT_PASSWORD_WEAK,
        )
        password_strength = self.create_account.verify_password_strength_weak()
        assert password_strength == True, f'password strength should be weak'

    @pytest.mark.negative
    def test_very_weak_password_input(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_VERY_WEAK,
            test_data.CREATE_ACCOUNT_PASSWORD_VERY_WEAK,
        )
        password_strength = self.create_account.verify_password_strength_very_weak()
        assert password_strength == True, f'password strength should be very weak'

    @pytest.mark.positive
    def test_better_password_input(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_BETTER,
            test_data.CREATE_ACCOUNT_PASSWORD_BETTER,
        )
        password_strength = self.create_account.verify_password_strength_better()
        assert password_strength == True, f'password strength should be better'

    @pytest.mark.positive
    def test_strong_password_input(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
        )
        password_strength = self.create_account.verify_password_strength_strong()
        assert password_strength == True, f'password strength should be strong'

    @pytest.mark.positive
    def test_strongest_password_input(self):
        self.create_account.fill_out_form_for_input_verification(
            test_data.CREATE_ACCOUNT_USERNAME_8_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONGEST,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONGEST,
        )
        password_strength = self.create_account.verify_password_strength_strongest()
        assert password_strength == True, f'password strength should be strongest'

    @classmethod
    def teardown_class(cls):
        if hasattr(cls, 'driver'):
            cls.driver.quit()