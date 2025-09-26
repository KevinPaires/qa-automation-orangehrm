import time

from pages.base_page import CreateAccountPage
from pages.login_page import LoginPage
from utils import test_data, config
from selenium import webdriver
import pytest

class TestUpdatingAccount:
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

    """ Positive Test Cases """

    @pytest.mark.positive
    def test_update_account_username_8_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATED_INITIAL_USERNAME_FIELD,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.CREATED_INITIAL_USERNAME_FIELD)
        time.sleep(3)
        self.create_account.update_the_created_account(test_data.UPDATED_USERNAME_FIELD_8_CHARS)
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FIELD_8_CHARS
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FIELD_8_CHARS} should be visible'

    @pytest.mark.positive
    def test_update_account_username_6_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATED_INITIAL_USERNAME_FIELD,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.CREATED_INITIAL_USERNAME_FIELD)
        time.sleep(3)
        self.create_account.update_the_created_account(test_data.UPDATED_USERNAME_FIELD_6_CHARS)
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FIELD_6_CHARS
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FIELD_6_CHARS} should be visible'

    @pytest.mark.positive
    def test_update_account_username_5_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATED_INITIAL_USERNAME_FIELD,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.CREATED_INITIAL_USERNAME_FIELD)
        time.sleep(3)
        self.create_account.update_the_created_account(test_data.UPDATED_USERNAME_FIELD_5_CHARS)
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FIELD_5_CHARS
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FIELD_5_CHARS} should be visible'

    @pytest.mark.positive
    def test_update_account_username_39_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATED_INITIAL_USERNAME_FIELD,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.CREATED_INITIAL_USERNAME_FIELD)
        time.sleep(3)
        self.create_account.update_the_created_account(test_data.UPDATED_USERNAME_FIELD_39_CHARS)
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FIELD_39_CHARS
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FIELD_39_CHARS} should be visible'

    @pytest.mark.positive
    def test_update_account_username_40_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.CREATED_INITIAL_USERNAME_FIELD,  # Fixed this line
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.CREATED_INITIAL_USERNAME_FIELD)
        time.sleep(3)
        self.create_account.update_the_created_account(test_data.UPDATED_USERNAME_FIELD_40_CHARS)
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FIELD_40_CHARS
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FIELD_40_CHARS} should be visible'

    """ Negative Test Cases """
    @pytest.mark.negative
    def test_invalid_username_2_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.INITIAL_USERNAME_FIELD_FOR_2_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.INITIAL_USERNAME_FIELD_FOR_2_CHARS)
        time.sleep(3)
        self.create_account.click_update_button()
        self.create_account.enter_updated_username_input(test_data.UPDATED_USERNAME_FIELD_2_CHARS)
        self.create_account.click_save_button()
        error_displayed = self.create_account.error_message_should_be_5_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_4_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.INITIAL_USERNAME_FIELD_FOR_4_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.INITIAL_USERNAME_FIELD_FOR_4_CHARS)
        time.sleep(3)
        self.create_account.click_update_button()
        self.create_account.enter_updated_username_input(test_data.UPDATED_USERNAME_FIELD_4_CHARS)
        self.create_account.click_save_button()
        error_displayed = self.create_account.error_message_should_be_5_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_empty_field(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.INITIAL_USERNAME_FIELD_FOR_EMPTY_FIELD,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.INITIAL_USERNAME_FIELD_FOR_EMPTY_FIELD)
        time.sleep(3)
        self.create_account.click_update_button()
        self.create_account.enter_updated_username_input(test_data.UPDATED_USERNAME_FIELD_EMPTY_FIELD)
        self.create_account.click_save_button()

        error_displayed = self.create_account.error_message_required()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_41_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.INITIAL_USERNAME_FIELD_FOR_41_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.INITIAL_USERNAME_FIELD_FOR_41_CHARS)
        time.sleep(3)
        self.create_account.click_update_button()
        self.create_account.enter_updated_username_input(test_data.UPDATED_USERNAME_FIELD_41_CHARS)
        self.create_account.click_save_button()
        error_displayed = self.create_account.error_message_should_be_less_than_40_characters()
        assert error_displayed == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_invalid_username_50_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.INITIAL_USERNAME_FIELD_FOR_50_CHARS,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.INITIAL_USERNAME_FIELD_FOR_50_CHARS)
        time.sleep(3)
        self.create_account.click_update_button()
        self.create_account.enter_updated_username_input(test_data.UPDATED_USERNAME_FIELD_50_CHARS)
        self.create_account.click_save_button()
        error_displayed = self.create_account.error_message_should_be_less_than_40_characters()
        assert error_displayed == True, f'error message is not displayed'

    """ Password Test Cases """
    @pytest.mark.positive
    def test_updating_password(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD, test_data.UPDATED_NEW_PASSWORD)
        self.create_account.click_save_button()
        time.sleep(2)
        self.create_account.click_search_button()
        username_visible = self.create_account.assert_username_visible_by_xpath(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD,
        )
        assert username_visible == True, f'{test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD} should be visible'

    @pytest.mark.negative
    def test_update_password_with_2_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_2,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_2)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD_2_CHARS, test_data.UPDATED_NEW_PASSWORD_2_CHARS)
        self.create_account.click_save_button()
        time.sleep(2)
        error_message = self.create_account.error_message_password_less_than_7_chars()
        assert error_message == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_update_password_more_than_64_chars(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_3,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_3)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD_OVER_64_CHARS, test_data.UPDATED_NEW_PASSWORD_OVER_64_CHARS)
        self.create_account.click_save_button()
        time.sleep(2)
        error_message = self.create_account.error_message_password_more_than_64_chars()
        assert error_message == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_update_password_mismatch(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_4,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_4)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD, test_data.UPDATED_MISMATCHED_PASSWORD)
        self.create_account.click_save_button()
        time.sleep(2)
        error_message = self.create_account.error_message_password_mismatch()
        assert error_message == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_update_password_empty_field(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_5,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_5)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD_EMPTY_FIELD, test_data.UPDATED_NEW_PASSWORD_EMPTY_FIELD)
        self.create_account.click_save_button()
        time.sleep(2)
        error_message = self.create_account.error_message_required()
        assert error_message == True, f'error message is not displayed'

    @pytest.mark.negative
    def test_update_password_missing_number(self):
        self.create_account.fill_out_form_for_long_chars(
            test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_6,
            test_data.CREATE_ACCOUNT_PASSWORD_STRONG,
            test_data.CREATE_ACCOUNT_CONFIRM_PASSWORD_STRONG,
        )
        time.sleep(2)
        self.create_account.search_for_the_username(test_data.UPDATED_USERNAME_FOR_NEW_PASSWORD_6)
        time.sleep(3)
        self.create_account.update_a_new_password(test_data.UPDATED_NEW_PASSWORD_NO_NUMBER, test_data.UPDATED_NEW_PASSWORD_NO_NUMBER)
        self.create_account.click_save_button()
        time.sleep(2)
        error_message = self.create_account.error_message_password_must_contain_1_num()
        assert error_message == True, f'error message is not displayed'

    @classmethod
    def teardown_class(cls):
        if hasattr(cls, 'driver'):
            cls.driver.quit()